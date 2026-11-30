"""CRUD e validações de campanha."""

from decimal import Decimal, InvalidOperation

from src.model.campanha_model import CampanhaModel


class CampanhaController:
    @staticmethod
    def contar():
        return CampanhaModel.contar()

    @staticmethod
    def listar():
        return CampanhaModel.listar()

    @staticmethod
    def _dados(nome, descricao, meta_valor):
        nome = (nome or "").strip()
        descricao = (descricao or "").strip() or None
        if not nome:
            raise ValueError("O nome da campanha é obrigatório.")
        if len(nome) > 100:
            raise ValueError("O nome da campanha deve ter no máximo 100 caracteres.")
        if descricao and len(descricao) > 300:
            raise ValueError("A descrição deve ter no máximo 300 caracteres.")
        try:
            meta = Decimal(str(meta_valor).replace(",", "."))
        except (InvalidOperation, ValueError, TypeError) as exc:
            raise ValueError("Valor da meta inválido.") from exc
        if not meta.is_finite() or meta <= 0:
            raise ValueError("A meta deve ser um valor positivo.")
        if meta.as_tuple().exponent < -2:
            raise ValueError("A meta deve ter no máximo 2 casas decimais.")
        if meta > Decimal("9999999999.99"):
            raise ValueError("Meta ultrapassa o limite de NUMBER(12,2).")
        return nome, descricao, meta

    @classmethod
    def inserir(cls, nome, descricao, meta_valor):
        return CampanhaModel.inserir(*cls._dados(nome, descricao, meta_valor))

    @classmethod
    def atualizar(cls, id_campanha, nome, descricao, meta_valor):
        if id_campanha <= 0:
            raise ValueError("ID da campanha deve ser positivo.")
        return CampanhaModel.atualizar(id_campanha, *cls._dados(nome, descricao, meta_valor))

    @staticmethod
    def tem_doacoes(id_campanha):
        return CampanhaModel.tem_doacoes(id_campanha)

    @staticmethod
    def excluir(id_campanha):
        return CampanhaModel.excluir(id_campanha)
