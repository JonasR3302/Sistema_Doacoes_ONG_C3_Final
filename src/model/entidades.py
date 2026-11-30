"""Objetos de domínio da ONG. Doação guarda referências a OBJETOS associados.

Os documentos MongoDB utilizam IDs para os relacionamentos, mas o modelo de
objetos representa as associações com instâncias de Doador e Campanha.
"""
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass
class Doador:
    id_doador: int
    nome: str
    cpf: str | None = None
    telefone: str | None = None
    email: str | None = None

    def get_id_doador(self): return self.id_doador
    def get_nome(self): return self.nome
    def get_cpf(self): return self.cpf
    def get_telefone(self): return self.telefone
    def get_email(self): return self.email
    def set_nome(self, nome): self.nome = nome
    def set_cpf(self, cpf): self.cpf = cpf
    def set_telefone(self, telefone): self.telefone = telefone
    def set_email(self, email): self.email = email
    def to_string(self): return f"Doador {self.id_doador}: {self.nome} ({self.cpf or 'sem CPF'})"


@dataclass
class Campanha:
    id_campanha: int
    nome: str
    descricao: str | None
    meta_valor: Decimal

    def get_id_campanha(self): return self.id_campanha
    def get_nome(self): return self.nome
    def get_descricao(self): return self.descricao
    def get_meta_valor(self): return self.meta_valor
    def set_nome(self, nome): self.nome = nome
    def set_descricao(self, descricao): self.descricao = descricao
    def set_meta_valor(self, valor): self.meta_valor = valor
    def to_string(self): return f"Campanha {self.id_campanha}: {self.nome}, meta R$ {self.meta_valor:.2f}"


@dataclass
class Doacao:
    id_doacao: int
    doador: Doador
    campanha: Campanha
    valor: Decimal
    data_doacao: datetime
    descricao: str | None = None

    def get_id_doacao(self): return self.id_doacao
    def get_doador(self): return self.doador
    def get_campanha(self): return self.campanha
    def get_valor(self): return self.valor
    def get_data_doacao(self): return self.data_doacao
    def get_descricao(self): return self.descricao
    def set_doador(self, doador): self.doador = doador
    def set_campanha(self, campanha): self.campanha = campanha
    def set_valor(self, valor): self.valor = valor
    def set_data_doacao(self, data): self.data_doacao = data
    def set_descricao(self, descricao): self.descricao = descricao
    def to_string(self):
        return (f"Doação {self.id_doacao}: {self.doador.nome} para {self.campanha.nome}, "
                f"R$ {self.valor:.2f}")
