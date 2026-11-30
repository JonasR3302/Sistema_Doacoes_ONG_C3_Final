"""Operações MongoDB da coleção doacao, com referências a doador e campanha."""
from src.model import database


def checar_vinculos(id_doador, id_campanha):
    if database.colecao("doador").find_one({"_id": id_doador}) is None:
        raise ValueError("O ID do doador não existe.")
    if database.colecao("campanha").find_one({"_id": id_campanha}) is None:
        raise ValueError("O ID da campanha não existe.")


class DoacaoModel:
    @staticmethod
    def contar():
        return database.colecao("doacao").count_documents({})

    @staticmethod
    def listar():
        pipeline = [
            {"$lookup": {"from": "doador", "localField": "id_doador",
                         "foreignField": "_id", "as": "doador"}},
            {"$lookup": {"from": "campanha", "localField": "id_campanha",
                         "foreignField": "_id", "as": "campanha"}},
            {"$unwind": {"path": "$doador", "preserveNullAndEmptyArrays": True}},
            {"$unwind": {"path": "$campanha", "preserveNullAndEmptyArrays": True}},
            {"$sort": {"_id": 1}},
        ]
        return [(d["_id"], d["id_doador"], d.get("doador", {}).get("nome", "[ausente]"),
                 d["id_campanha"], d.get("campanha", {}).get("nome", "[ausente]"),
                 database.decimal(d["valor"]), d["data_doacao"], d.get("descricao"))
                for d in database.colecao("doacao").aggregate(pipeline)]

    @staticmethod
    def inserir(id_doador, id_campanha, valor, data_doacao, descricao):
        checar_vinculos(id_doador, id_campanha)
        return database.inserir_com_id(database.colecao("doacao"),
            {"id_doador": id_doador, "id_campanha": id_campanha,
             "valor": database.decimal128(valor), "data_doacao": data_doacao,
             "descricao": descricao})

    @staticmethod
    def atualizar(id_doacao, id_doador, id_campanha, valor, data_doacao, descricao):
        coll = database.colecao("doacao")
        if coll.find_one({"_id": id_doacao}) is None:
            return 0
        checar_vinculos(id_doador, id_campanha)
        return coll.update_one({"_id": id_doacao},
            {"$set": {"id_doador": id_doador, "id_campanha": id_campanha,
                      "valor": database.decimal128(valor),
                      "data_doacao": data_doacao, "descricao": descricao}}).matched_count

    @staticmethod
    def excluir(id_doacao):
        return database.colecao("doacao").delete_one({"_id": id_doacao}).deleted_count
