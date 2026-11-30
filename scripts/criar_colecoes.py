"""Criação idempotente das coleções correspondentes a DOADOR, CAMPANHA, DOACAO."""
from src.model.database import criar_colecoes, colecao


def main():
    criar_colecoes()
    print("Coleções MongoDB prontas:")
    for nome in ("doador", "campanha", "doacao"):
        print(f" - {nome}: {colecao(nome).count_documents({})} documentos")


if __name__ == "__main__":
    main()
