"""Validação da doação e vínculo com doador/campanha antes de gravar no Oracle."""

from datetime import datetime
from decimal import Decimal, InvalidOperation

from src.model.doacao_model import DoacaoModel


class DoacaoController:
    @staticmethod
    def contar():
        return DoacaoModel.contar()

    @staticmethod
    def listar():
        return DoacaoModel.listar()

    @staticmethod
    def _dados(id_doador, id_campanha, valor, data_doacao, descricao):
        if id_doador <= 0:
            raise ValueError("ID do doador deve ser positivo.")
        if id_campanha <= 0:
            raise ValueError("ID da campanha deve ser positivo.")
        try:
            valor = Decimal(str(valor).replace(",", "."))
        except (InvalidOperation, TypeError, ValueError) as exc:
            raise ValueError("Valor da doação inválido.") from exc
        if not valor.is_finite() or valor <= 0 or valor.as_tuple().exponent < -2:
            raise ValueError("O valor deve ser positivo e ter no máximo 2 casas decimais.")
        if valor > Decimal("99999999.99"):
            raise ValueError("Valor ultrapassa o limite de NUMBER(10,2).")
        try:
            data = datetime.strptime(data_doacao.strip(), "%Y-%m-%d")
        except (ValueError, AttributeError) as exc:
            raise ValueError("Data inválida. Informe AAAA-MM-DD (ex.: 2026-11-17).") from exc
        descricao = (descricao or "").strip() or None
        if descricao is not None and len(descricao) > 200:
            raise ValueError("A descrição deve ter no máximo 200 caracteres.")
        return id_doador, id_campanha, valor, data, descricao

    @classmethod
    def inserir(cls, id_doador, id_campanha, valor, data_doacao, descricao):
        return DoacaoModel.inserir(*cls._dados(id_doador, id_campanha, valor, data_doacao, descricao))

    @classmethod
    def atualizar(cls, id_doacao, id_doador, id_campanha, valor, data_doacao, descricao):
        if id_doacao <= 0:
            raise ValueError("ID da doação deve ser positivo.")
        return DoacaoModel.atualizar(id_doacao, *cls._dados(id_doador, id_campanha, valor, data_doacao, descricao))

    @staticmethod
    def excluir(id_doacao):
        return DoacaoModel.excluir(id_doacao)
