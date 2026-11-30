"""Acesso ao MongoDB da C3."""
from src.model.database import cliente, banco


class ConexaoMongoDB:
    def conectar(self):
        return banco()

    def fechar(self):
        # Cliente compartilhado da aplicação gerencia o pool de conexões.
        cliente().close()
