"""Entrada simples para VS Code: abra este arquivo e clique em Executar (▶).

Na primeira execução, cria .venv e instala requirements.txt dentro dele.
Não modifica os pacotes do Python do Ubuntu (PEP 668).
O MongoDB precisa estar iniciado e acessível.
"""

import getpass
import hashlib
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent
VENV = RAIZ / '.venv'
REQUISITOS = RAIZ / 'requirements.txt'
MARCADOR = VENV / '.requisitos_c3_sha256'


def python_venv():
    if os.name == 'nt':
        return VENV / 'Scripts' / 'python.exe'
    return VENV / 'bin' / 'python'


def executar_comando(comando):
    """Exibe a saída no terminal integrado do VS Code."""
    return subprocess.run([str(item) for item in comando], cwd=str(RAIZ), check=True)


def preparar_ambiente():
    """Cria ambiente isolado, instala dependências e relança nele se necessário.

    Retorna None quando já estamos no .venv, ou o código de saída do filho.
    """
    interpretador = python_venv()
    if not interpretador.is_file():
        print('Primeira execução: criando o ambiente virtual .venv do projeto...')
        try:
            executar_comando([sys.executable, '-m', 'venv', VENV])
        except (OSError, subprocess.CalledProcessError):
            print('Não foi possível criar .venv. Verifique se o Python tem suporte a venv.')
            print('No Linux, a instalação python3-venv pode ser necessária.')
            return 1

    assinatura = hashlib.sha256(REQUISITOS.read_bytes()).hexdigest()
    instalado = MARCADOR.is_file() and MARCADOR.read_text(encoding='utf-8').strip() == assinatura
    if not instalado:
        print('Preparando dependências dentro de .venv (internet necessária na primeira instalação)...')
        try:
            executar_comando([interpretador, '-m', 'pip', 'install', '--disable-pip-version-check', '-r', REQUISITOS])
        except (OSError, subprocess.CalledProcessError):
            print('Não foi possível instalar as bibliotecas em .venv.')
            print('Verifique a conexão com a internet e o arquivo requirements.txt.')
            return 1
        MARCADOR.write_text(assinatura + '\n', encoding='utf-8')

    # A execução iniciada pelo Python padrão do VS Code é transferida para .venv.
    # Usar subprocess mantém entrada/saída no terminal integrado e funciona em Windows/Linux.
    if Path(sys.prefix).resolve() != VENV.resolve():
        print('Iniciando o sistema com o Python isolado de .venv...\n', flush=True)
        try:
            return subprocess.run([str(interpretador), str(RAIZ / 'executar.py')], cwd=str(RAIZ)).returncode
        except OSError as exc:
            print(f'Não foi possível executar o Python de .venv: {exc}')
            return 1
    return None


def preparar_configuracao():
    from src.utils.config_mongodb import carregar_env

    carregar_env()
    if os.getenv('MONGODB_URI'):
        return

    print('\nPRIMEIRO ACESSO: configure a conexão ao MongoDB.')
    print('Os dados serão guardados somente em .env, que NÃO é enviado ao GitHub.')
    servidor = input('Servidor MongoDB [localhost]: ').strip() or 'localhost'
    porta = input('Porta [27017]: ').strip() or '27017'
    usuario = input('Usuário MongoDB (Enter se sem autenticação): ').strip()
    if usuario:
        senha = getpass.getpass('Senha MongoDB (não aparece na tela): ')
        banco_auth = input('Banco de autenticação [admin]: ').strip() or 'admin'
        uri = (f'mongodb://{quote(usuario, safe="")}:{quote(senha, safe="")}'
               f'@{servidor}:{porta}/?authSource={quote(banco_auth, safe="")}')
    else:
        uri = f'mongodb://{servidor}:{porta}'
    nome_banco = input('Nome do banco do projeto [ong_doacoes_c3]: ').strip() or 'ong_doacoes_c3'
    destino = RAIZ / '.env'
    destino.write_text(f'MONGODB_URI={uri}\nMONGODB_DB={nome_banco}\n', encoding='utf-8')
    try:
        destino.chmod(0o600)
    except OSError:
        pass
    os.environ['MONGODB_URI'] = uri
    os.environ['MONGODB_DB'] = nome_banco
    print('Configuração local salva. Nas próximas execuções não será necessário informar novamente.\n')


def main():
    os.chdir(RAIZ)
    resultado = preparar_ambiente()
    if resultado is not None:
        return resultado

    try:
        preparar_configuracao()
        from src.model.database import criar_colecoes
        criar_colecoes()  # Cria somente as coleções ausentes, sem apagar dados.
        from src.main import main as executar_sistema
        executar_sistema()
    except (KeyboardInterrupt, EOFError):
        print('\nExecução encerrada.')
    except Exception as exc:
        print(f'\nNão foi possível iniciar a aplicação: {exc}')
        print('Verifique o MongoDB e as credenciais no arquivo local .env.')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
