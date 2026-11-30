"""Relatórios disponíveis no menu do sistema."""

from src.model.relatorios_model import RelatoriosModel


class RelatoriosController:
    @staticmethod
    def doacoes_por_doador():
        return RelatoriosModel.doacoes_por_doador()

    @staticmethod
    def historico_doacoes():
        return RelatoriosModel.historico_doacoes()

    @staticmethod
    def arrecadacao_por_campanha():
        return RelatoriosModel.arrecadacao_por_campanha()
