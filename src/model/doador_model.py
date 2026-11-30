"""Operações MongoDB da coleção doador."""
from src.model import database


class DoadorModel:
    @staticmethod
    def contar():
        return database.colecao("doador").count_documents({})

    @staticmethod
    def listar():
        return [(r["_id"], r["nome"], r.get("cpf"), r.get("telefone"), r.get("email"))
                for r in database.colecao("doador").find({}).sort("_id", 1)]

    @staticmethod
    def inserir(nome, cpf, telefone, email):
        return database.inserir_com_id(database.colecao("doador"),
            {"nome": nome, "cpf": cpf, "telefone": telefone, "email": email})

    @staticmethod
    def atualizar(id_doador, nome, cpf, telefone, email):
        try:
            return database.colecao("doador").update_one({"_id": id_doador},
                {"$set": {"nome": nome, "cpf": cpf, "telefone": telefone,
                          "email": email}}).matched_count
        except Exception as exc:
            from pymongo.errors import DuplicateKeyError
            if isinstance(exc, DuplicateKeyError):
                raise ValueError("Já existe um doador com esse CPF.") from exc
            raise

    @staticmethod
    def tem_doacoes(id_doador):
        return database.colecao("doacao").count_documents({"id_doador": id_doador}) > 0

    @staticmethod
    def excluir(id_doador):
        if DoadorModel.tem_doacoes(id_doador):
            raise ValueError("Não é possível excluir um doador com doações vinculadas.")
        return database.colecao("doador").delete_one({"_id": id_doador}).deleted_count
