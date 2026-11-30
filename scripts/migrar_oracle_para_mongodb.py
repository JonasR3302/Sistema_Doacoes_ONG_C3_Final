"""Migra dados C2 (Oracle) -> C3 (MongoDB), preservando IDs e associações.

Não executado automaticamente: o aplicativo C3 funciona sem Oracle.
Uso: python -m scripts.migrar_oracle_para_mongodb [--simular]
Requer: pip install -r requirements-migracao.txt e credenciais Oracle.
"""
import argparse
import os
from datetime import datetime
from decimal import Decimal

from src.model import database


def conectar_oracle():
    try:
        import oracledb
    except ImportError as exc:
        raise RuntimeError("Instale requirements-migracao.txt para habilitar a migração.") from exc
    usuario = os.getenv("ORACLE_USER", "").strip()
    senha = os.getenv("ORACLE_PASSWORD", "")
    if not usuario or not senha:
        raise ValueError("Configure ORACLE_USER e ORACLE_PASSWORD para migrar dados.")
    dsn = os.getenv("ORACLE_DSN", "localhost:1521/XEPDB1")
    return oracledb.connect(user=usuario, password=senha, dsn=dsn)


def consultar_oracle(conexao):
    """Lê todas as 3 tabelas do C2. Não altera nem exclui dados no Oracle."""
    consultas = {
        "doador": "SELECT id_doador, nome, cpf, telefone, email FROM doador ORDER BY id_doador",
        "campanha": "SELECT id_campanha, nome, descricao, meta_valor FROM campanha ORDER BY id_campanha",
        "doacao": ("SELECT id_doacao, id_doador, id_campanha, valor, data_doacao, descricao "
                   "FROM doacao ORDER BY id_doacao"),
    }
    with conexao.cursor() as cursor:
        resultado = {}
        for colecao, sql in consultas.items():
            try:
                cursor.execute(sql)
                resultado[colecao] = cursor.fetchall()
            except Exception as exc:
                raise RuntimeError(
                    f"Falhou ao consultar a tabela {colecao.upper()} do C2. "
                    "Confira se a CAMPANHA foi criada no Oracle e DOACAO possui "
                    "id_campanha antes de migrar (veja c2_oracle/sql/)."
                ) from exc
        return resultado


def para_documentos(dados):
    """Converte linhas Oracle em BSON apropriado para MongoDB."""
    doadores = [{"_id": int(id_), "nome": nome, "cpf": cpf,
                 "telefone": telefone, "email": email}
                for id_, nome, cpf, telefone, email in dados["doador"]]
    campanhas = [{"_id": int(id_), "nome": nome, "descricao": descricao,
                  "meta_valor": database.decimal128(Decimal(str(meta)))}
                 for id_, nome, descricao, meta in dados["campanha"]]
    doacoes = [{"_id": int(id_), "id_doador": int(id_doador),
                "id_campanha": int(id_campanha),
                "valor": database.decimal128(Decimal(str(valor))),
                "data_doacao": data if isinstance(data, datetime) else datetime.combine(data, datetime.min.time()),
                "descricao": descricao}
               for id_, id_doador, id_campanha, valor, data, descricao in dados["doacao"]]
    ids_doador = {d["_id"] for d in doadores}
    ids_campanha = {c["_id"] for c in campanhas}
    for d in doacoes:
        if d["id_doador"] not in ids_doador or d["id_campanha"] not in ids_campanha:
            raise ValueError(f"Doação {d['_id']} referencia doador/campanha inexistente no Oracle.")
    return {"doador": doadores, "campanha": campanhas, "doacao": doacoes}


def migrar(documentos, simular=False):
    """Cria coleções e copia sem sobrescrever documentos MongoDB preexistentes.

    Em reexecução, IDs existentes são preservados sem alteração (idempotência).
    """
    database.criar_colecoes()
    for nome, docs in documentos.items():
        coll = database.colecao(nome)
        # Diante de qualquer colisão de _id, não sobrescreve dados criados no C3.
        presentes = [doc["_id"] for doc in docs if coll.find_one({"_id": doc["_id"]}, {"_id": 1})]
        if presentes:
            print(f"ATENÇÃO: {nome}: {len(presentes)} ID(s) já existem no MongoDB; serão mantidos.")
        print(f"{nome}: {len(docs)} registros encontrados no Oracle")
        if simular:
            continue
        inseridos = 0
        for doc in docs:
            resultado = coll.update_one({"_id": doc["_id"]},
                                         {"$setOnInsert": doc}, upsert=True)
            if resultado.upserted_id is not None:
                inseridos += 1
        print(f"  migrados: {inseridos}; já existentes: {len(docs) - inseridos}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simular", action="store_true",
                        help="consulta Oracle e MongoDB, mas não insere documentos")
    args = parser.parse_args()
    print("Consultando tabelas Oracle C2...")
    conn = conectar_oracle()
    try:
        documentos = para_documentos(consultar_oracle(conn))
    finally:
        conn.close()
    migrar(documentos, simular=args.simular)
    print("Migração finalizada." if not args.simular else "Simulação finalizada, sem inserir documentos.")


if __name__ == "__main__":
    main()
