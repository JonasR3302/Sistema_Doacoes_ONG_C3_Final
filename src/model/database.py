"""Conexão MongoDB e operações comuns, sem ORM e sem SQL.

Documentos usam _id numérico para preservar as chaves do projeto C2.
As referências entre coleções são id_doador e id_campanha, validadas pelo app.
"""
import os
from decimal import Decimal
from functools import lru_cache

from src.utils.config_mongodb import carregar_env


@lru_cache(maxsize=1)
def cliente():
    try:
        from pymongo import MongoClient
    except ImportError as exc:
        raise RuntimeError("Instale as dependências: python -m pip install -r requirements.txt") from exc
    carregar_env()
    uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    conexao = MongoClient(uri, serverSelectionTimeoutMS=4500)
    conexao.admin.command("ping")
    return conexao


def banco():
    carregar_env()
    nome = os.getenv("MONGODB_DB", "ong_doacoes_c3").strip()
    if not nome:
        raise ValueError("MONGODB_DB não pode ficar vazio.")
    return cliente()[nome]


def colecao(nome):
    if nome not in ("doador", "campanha", "doacao"):
        raise ValueError(f"Coleção não reconhecida: {nome}")
    return banco()[nome]


def criar_colecoes():
    """Cria coleções correspondentes a todas as tabelas da C2, sem apagar dados."""
    db = banco()
    atuais = set(db.list_collection_names())
    for nome in ("doador", "campanha", "doacao"):
        if nome not in atuais:
            db.create_collection(nome)
    db["doador"].create_index("cpf", unique=True,
        partialFilterExpression={"cpf": {"$type": "string"}}, name="uq_doador_cpf")
    db["doacao"].create_index("id_doador", name="ix_doacao_doador")
    db["doacao"].create_index("id_campanha", name="ix_doacao_campanha")


def proximo_id(coll):
    """Gera chave inteira para _id; duplicidade concorrente tratada no insert.

    Suficiente para o uso pequeno em console; _id é garantido único pelo MongoDB.
    """
    ultimo = coll.find_one({}, {"_id": 1}, sort=[("_id", -1)])
    return int(ultimo["_id"]) + 1 if ultimo else 1


def inserir_com_id(coll, documento):
    from pymongo.errors import DuplicateKeyError
    for _ in range(8):
        novo = dict(documento, _id=proximo_id(coll))
        try:
            coll.insert_one(novo)
            return 1
        except DuplicateKeyError:
            # Se houve conflito no _id por uso concorrente, tenta outro ID;
            # outros índices únicos (CPF) devem falhar com mensagem explícita.
            if coll.find_one({"_id": novo["_id"]}, {"_id": 1}) is None:
                raise ValueError("Já existe um doador com esse CPF.") from None
    raise RuntimeError("Não foi possível atribuir um ID. Tente novamente.")


def decimal128(valor):
    from bson.decimal128 import Decimal128
    return Decimal128(str(valor))


def decimal(valor):
    from bson.decimal128 import Decimal128
    if isinstance(valor, Decimal128):
        return valor.to_decimal()
    return Decimal(str(valor))


def decimal_ou_zero(valor):
    return decimal(valor) if valor is not None else Decimal("0")
