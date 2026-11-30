"""Aplicação C3: CRUD em MongoDB (sem acesso ao Oracle na execução normal)."""

from datetime import datetime, date
from decimal import Decimal

from src.controller.doador_controller import DoadorController
from src.controller.campanha_controller import CampanhaController
from src.controller.doacao_controller import DoacaoController
from src.controller.relatorios_controller import RelatoriosController
from src.model import database

PROFESSOR = "Howard Roatti"
DISCIPLINA = "Banco de Dados"
SEMESTRE = "2026/2"
INTEGRANTES = [
    "Jonas Rodrigues da Silva",
    "Shayanne Duarte da Costa",
    "Valeria Leonidio Silva"
]


def pausar():
    input("\nPressione ENTER para continuar...")


def ler_int(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor <= 0:
                print("Digite um ID inteiro maior que zero.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_float(mensagem):
    while True:
        try:
            valor = Decimal(input(mensagem).replace(",", "."))
            if not valor.is_finite() or valor <= 0:
                print("O valor deve ser numérico e maior que zero.")
                continue
            return valor
        except (ValueError, ArithmeticError):
            print("Digite um valor numérico válido. Exemplo: 25.50")


def mostrar_tabela(titulo, linhas):
    print("\n" + "=" * 76)
    print(titulo)
    print("=" * 76)
    if not linhas:
        print("Nenhum registro encontrado.")
    else:
        for linha in linhas:
            def exibir(valor):
                if valor is None:
                    return ""
                if isinstance(valor, (date, datetime)):
                    return valor.strftime("%d/%m/%Y")
                if isinstance(valor, Decimal):
                    return f"{valor:.2f}"
                return str(valor)
            print(" | ".join(exibir(v) for v in linha))


def splash():
    print("\n" + "=" * 58)
    print("       SISTEMA DE DOAÇÕES PARA ONG — C3 / MongoDB")
    print("=" * 58)
    print("Integrantes:")
    for nome in INTEGRANTES:
        print(" - " + nome)
    print(f"Professor: {PROFESSOR} | Disciplina: {DISCIPLINA} | Semestre: {SEMESTRE}")
    try:
        database.criar_colecoes()
        print("\nQuantidade de documentos no MongoDB:")
        print(f" - Doadores:  {DoadorController.contar()}")
        print(f" - Campanhas: {CampanhaController.contar()}")
        print(f" - Doações:   {DoacaoController.contar()}")
    except Exception as erro:
        print("\nNão foi possível consultar o banco de dados.")
        print("Confira se o MongoDB está ativo e a variável MONGODB_URI está correta.")
        print("Leia a seção de instalação/migração no README.md.")
        print("Detalhe:", erro)
        raise SystemExit(1)
    print("=" * 58)


def inserir():
    cd, cc, co = DoadorController(), CampanhaController(), DoacaoController()
    while True:
        print("\nINSERIR REGISTRO\n1 - Doador\n2 - Campanha\n3 - Doação\n0 - Voltar")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                nome = input("Nome: ").strip()
                cpf = input("CPF (pode deixar vazio): ").strip()
                telefone = input("Telefone: ").strip()
                email = input("E-mail: ").strip()
                qtd = cd.inserir(nome, cpf, telefone, email)
                print("Doador cadastrado com sucesso!" if qtd else "Nenhum registro inserido.")
            elif op == "2":
                nome = input("Nome da campanha: ").strip()
                descricao = input("Descrição da campanha (opcional): ").strip()
                meta = ler_float("Meta de arrecadação em R$: ")
                qtd = cc.inserir(nome, descricao, meta)
                print("Campanha cadastrada com sucesso!" if qtd else "Nenhum registro inserido.")
            elif op == "3":
                doadores, campanhas = cd.listar(), cc.listar()
                mostrar_tabela("DOADORES (ID | NOME | CPF | TELEFONE | E-MAIL)", doadores)
                mostrar_tabela("CAMPANHAS (ID | NOME | DESCRIÇÃO | META)", campanhas)
                if not doadores or not campanhas:
                    print("Cadastre ao menos um doador e uma campanha antes de inserir doações.")
                else:
                    id_doador = ler_int("ID do doador: ")
                    id_campanha = ler_int("ID da campanha: ")
                    valor = ler_float("Valor da doação (ex.: 50,00): ")
                    data = input("Data da doação (AAAA-MM-DD): ").strip()
                    descricao = input("Descrição da doação (opcional): ").strip()
                    qtd = co.inserir(id_doador, id_campanha, valor, data, descricao)
                    print("Doação cadastrada com sucesso!" if qtd else "Nenhum registro inserido.")
            elif op == "0":
                return
            else:
                print("Opção inválida.")
                continue
        except Exception as erro:
            print("Não foi possível inserir o registro:", erro)
        if input("Deseja inserir outro registro? (s/n): ").strip().lower() != "s":
            return


def atualizar():
    cd, cc, co = DoadorController(), CampanhaController(), DoacaoController()
    while True:
        print("\nATUALIZAR REGISTRO\n1 - Doador\n2 - Campanha\n3 - Doação\n0 - Voltar")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                mostrar_tabela("DOADORES (ID | NOME | CPF | TELEFONE | E-MAIL)", cd.listar())
                id_reg = ler_int("ID do doador a atualizar: ")
                nome = input("Novo nome: ").strip()
                cpf = input("Novo CPF: ").strip()
                telefone = input("Novo telefone: ").strip()
                email = input("Novo e-mail: ").strip()
                qtd = cd.atualizar(id_reg, nome, cpf, telefone, email)
            elif op == "2":
                mostrar_tabela("CAMPANHAS (ID | NOME | DESCRIÇÃO | META)", cc.listar())
                id_reg = ler_int("ID da campanha a atualizar: ")
                nome = input("Novo nome da campanha: ").strip()
                descricao = input("Nova descrição (opcional): ").strip()
                meta = ler_float("Nova meta de arrecadação em R$: ")
                qtd = cc.atualizar(id_reg, nome, descricao, meta)
            elif op == "3":
                mostrar_tabela("DOAÇÕES (ID | ID DOADOR | DOADOR | ID CAMPANHA | CAMPANHA | VALOR | DATA | DESCRIÇÃO)", co.listar())
                id_reg = ler_int("ID da doação a atualizar: ")
                mostrar_tabela("DOADORES (ID | NOME | CPF | TELEFONE | E-MAIL)", cd.listar())
                mostrar_tabela("CAMPANHAS (ID | NOME | DESCRIÇÃO | META)", cc.listar())
                id_doador = ler_int("Novo ID do doador: ")
                id_campanha = ler_int("Novo ID da campanha: ")
                valor = ler_float("Novo valor: ")
                data = input("Nova data (AAAA-MM-DD): ").strip()
                descricao = input("Nova descrição: ").strip()
                qtd = co.atualizar(id_reg, id_doador, id_campanha, valor, data, descricao)
            elif op == "0":
                return
            else:
                print("Opção inválida.")
                continue
            if qtd:
                print("Registro atualizado com sucesso. Dados atuais:")
                if op == "1":
                    linhas = [r for r in cd.listar() if r[0] == id_reg]
                    mostrar_tabela("DOADOR ATUALIZADO", linhas)
                elif op == "2":
                    linhas = [r for r in cc.listar() if r[0] == id_reg]
                    mostrar_tabela("CAMPANHA ATUALIZADA", linhas)
                else:
                    linhas = [r for r in co.listar() if r[0] == id_reg]
                    mostrar_tabela("DOAÇÃO ATUALIZADA", linhas)
            else:
                print("Nenhum registro encontrado com esse ID.")
        except Exception as erro:
            print("Não foi possível atualizar:", erro)
        if input("Deseja atualizar outro registro? (s/n): ").strip().lower() != "s":
            return


def remover():
    cd, cc, co = DoadorController(), CampanhaController(), DoacaoController()
    while True:
        print("\nREMOVER REGISTRO\n1 - Doador\n2 - Campanha\n3 - Doação\n0 - Voltar")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                mostrar_tabela("DOADORES (ID | NOME | CPF | TELEFONE | E-MAIL)", cd.listar())
                id_reg = ler_int("ID do doador a remover: ")
                if input("Confirma a exclusão? (s/n): ").strip().lower() != "s":
                    print("Exclusão cancelada.")
                    return
                if cd.tem_doacoes(id_reg):
                    print("Não é possível remover: há doações vinculadas a este doador.")
                    print("Remova as doações individualmente ou transfira-as antes.")
                else:
                    qtd = cd.excluir(id_reg)
                    print("Doador removido." if qtd else "ID não encontrado.")
            elif op == "2":
                mostrar_tabela("CAMPANHAS (ID | NOME | DESCRIÇÃO | META)", cc.listar())
                id_reg = ler_int("ID da campanha a remover: ")
                if input("Confirma a exclusão? (s/n): ").strip().lower() != "s":
                    print("Exclusão cancelada.")
                    return
                if cc.tem_doacoes(id_reg):
                    print("Não é possível remover: há doações vinculadas a esta campanha.")
                    print("Primeiro transfira as doações para outra campanha ou remova as doações individualmente.")
                else:
                    qtd = cc.excluir(id_reg)
                    print("Campanha removida." if qtd else "ID não encontrado.")
            elif op == "3":
                mostrar_tabela("DOAÇÕES (ID | ID DOADOR | DOADOR | ID CAMPANHA | CAMPANHA | VALOR | DATA | DESCRIÇÃO)", co.listar())
                id_reg = ler_int("ID da doação a remover: ")
                if input("Confirma a exclusão? (s/n): ").strip().lower() == "s":
                    qtd = co.excluir(id_reg)
                    print("Doação removida." if qtd else "ID não encontrado.")
                else:
                    print("Exclusão cancelada.")
                    return
            elif op == "0":
                return
            else:
                print("Opção inválida.")
                continue
        except Exception as erro:
            print("Não foi possível remover:", erro)
        if input("Deseja remover outro registro? (s/n): ").strip().lower() != "s":
            return


def relatorios():
    cr = RelatoriosController()
    while True:
        print("\nRELATÓRIOS\n1 - Total de doações por doador ($group + $sum)\n2 - Histórico de doações com campanha ($lookup)\n3 - Arrecadação por campanha e meta ($group + $sum)\n0 - Voltar")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                mostrar_tabela("ID | DOADOR | QUANTIDADE DE DOAÇÕES | TOTAL DOADO (R$)", cr.doacoes_por_doador())
            elif op == "2":
                mostrar_tabela("ID DOAÇÃO | DOADOR | CAMPANHA | VALOR | DATA | DESCRIÇÃO", cr.historico_doacoes())
            elif op == "3":
                mostrar_tabela("ID CAMPANHA | CAMPANHA | META | QTD DOAÇÕES | ARRECADADO | META ATINGIDA (%)", cr.arrecadacao_por_campanha())
            elif op == "0":
                return
            else:
                print("Opção inválida.")
                continue
        except Exception as erro:
            print("Erro ao gerar relatório:", erro)
        pausar()


def listar_registros():
    cd, cc, co = DoadorController(), CampanhaController(), DoacaoController()
    while True:
        print("\nLISTAR REGISTROS\n1 - Doadores\n2 - Campanhas\n3 - Doações\n0 - Voltar")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                mostrar_tabela("DOADORES (ID | NOME | CPF | TELEFONE | E-MAIL)", cd.listar())
            elif op == "2":
                mostrar_tabela("CAMPANHAS (ID | NOME | DESCRIÇÃO | META)", cc.listar())
            elif op == "3":
                mostrar_tabela("DOAÇÕES (ID | ID DOADOR | DOADOR | ID CAMPANHA | CAMPANHA | VALOR | DATA | DESCRIÇÃO)", co.listar())
            elif op == "0":
                return
            else:
                print("Opção inválida.")
                continue
        except Exception as erro:
            print("Erro ao listar registros:", erro)
        pausar()


def main():
    splash()
    while True:
        print("\nMENU PRINCIPAL")
        print("1 - Relatórios")
        print("2 - Inserir registros")
        print("3 - Remover registros")
        print("4 - Atualizar registros")
        print("5 - Listar registros")
        print("0 - Sair")
        op = input("Escolha uma opção: ").strip()
        if op == "1":
            relatorios()
        elif op == "2":
            inserir()
        elif op == "3":
            remover()
        elif op == "4":
            atualizar()
        elif op == "5":
            listar_registros()
        elif op == "0":
            print("Obrigado por utilizar o Sistema de Doações para ONG!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
