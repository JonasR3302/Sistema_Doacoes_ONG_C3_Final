"""Dados fictícios para demonstrar C3 sem utilizar Oracle (somente banco VAZIO).

Execute python -m scripts.popular_exemplo a partir da raiz do projeto.
"""
from src.model import database
from src.controller.doador_controller import DoadorController
from src.controller.campanha_controller import CampanhaController
from src.controller.doacao_controller import DoacaoController


def main():
    database.criar_colecoes()
    if any(database.colecao(nome).count_documents({}) for nome in ("doador", "campanha", "doacao")):
        raise SystemExit("O banco não está vazio. Este script não altera dados existentes.")
    dc = DoadorController()
    cc = CampanhaController()
    do = DoacaoController()
    dc.inserir("Ana Souza", "111.222.333-44", "27999990000", "ana@example.com")
    dc.inserir("Carlos Lima", "222.333.444-55", "27988880000", "carlos@example.com")
    cc.inserir("Alimentos para Famílias", "Cestas básicas", "2000.00")
    cc.inserir("Material Escolar", "Kits para estudantes", "1500.00")
    do.inserir(1, 1, "100.50", "2026-11-01", "Doação de exemplo")
    do.inserir(2, 1, "75.00", "2026-11-02", "Doação de exemplo")
    do.inserir(1, 2, "50.00", "2026-11-03", "Doação de exemplo")
    print("Dados fictícios inseridos: 2 doadores, 2 campanhas, 3 doações.")


if __name__ == "__main__":
    main()
