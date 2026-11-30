"""Operações MongoDB da coleção campanha."""
from src.model import database


class CampanhaModel:
    @staticmethod
    def contar():
        return database.colecao("campanha").count_documents({})

    @staticmethod
    def listar():
        return [(r["_id"], r["nome"], r.get("descricao"), database.decimal(r["meta_valor"]))
                for r in database.colecao("campanha").find({}).sort("_id", 1)]

    @staticmethod
    def inserir(nome, descricao, meta_valor):
        return database.inserir_com_id(database.colecao("campanha"),
            {"nome": nome, "descricao": descricao, "meta_valor": database.decimal128(meta_valor)})

    @staticmethod
    def atualizar(id_campanha, nome, descricao, meta_valor):
        return database.colecao("campanha").update_one({"_id": id_campanha},
            {"$set": {"nome": nome, "descricao": descricao,
                      "meta_valor": database.decimal128(meta_valor)}}).matched_count

    @staticmethod
    def tem_doacoes(id_campanha):
        return database.colecao("doacao").count_documents({"id_campanha": id_campanha}) > 0

    @staticmethod
    def excluir(id_campanha):
        if CampanhaModel.tem_doacoes(id_campanha):
            raise ValueError("Não é possível excluir uma campanha com doações vinculadas.")
        return database.colecao("campanha").delete_one({"_id": id_campanha}).deleted_count
