"""Validações e operações de doador chamadas pelo menu principal."""

from src.model.doador_model import DoadorModel


class DoadorController:
    @staticmethod
    def contar():
        return DoadorModel.contar()

    @staticmethod
    def listar():
        return DoadorModel.listar()

    @staticmethod
    def _dados(nome, cpf, telefone, email):
        nome = nome.strip()
        if not nome:
            raise ValueError("O nome do doador é obrigatório.")
        if len(nome) > 100:
            raise ValueError("O nome deve ter no máximo 100 caracteres.")
        cpf = (cpf or "").strip() or None
        telefone = (telefone or "").strip() or None
        email = (email or "").strip() or None
        if cpf is not None and len(cpf) > 14:
            raise ValueError("O CPF deve ter no máximo 14 caracteres.")
        if telefone is not None and len(telefone) > 20:
            raise ValueError("O telefone deve ter no máximo 20 caracteres.")
        if email is not None and len(email) > 120:
            raise ValueError("O e-mail deve ter no máximo 120 caracteres.")
        return nome, cpf, telefone, email

    @classmethod
    def inserir(cls, nome, cpf, telefone, email):
        return DoadorModel.inserir(*cls._dados(nome, cpf, telefone, email))

    @classmethod
    def atualizar(cls, id_doador, nome, cpf, telefone, email):
        if id_doador <= 0:
            raise ValueError("ID do doador deve ser positivo.")
        return DoadorModel.atualizar(id_doador, *cls._dados(nome, cpf, telefone, email))

    @staticmethod
    def tem_doacoes(id_doador):
        return DoadorModel.tem_doacoes(id_doador)

    @staticmethod
    def excluir(id_doador):
        return DoadorModel.excluir(id_doador)

    @staticmethod
    def excluir_com_doacoes(id_doador):
        return DoadorModel.excluir_com_doacoes(id_doador)
