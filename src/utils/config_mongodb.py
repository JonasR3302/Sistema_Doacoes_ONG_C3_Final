"""Carrega configuração local sem bibliotecas adicionais nem publicar credenciais."""
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def carregar_env():
    caminho = RAIZ / '.env'
    if not caminho.is_file():
        return
    for linha in caminho.read_text(encoding='utf-8').splitlines():
        linha = linha.strip()
        if not linha or linha.startswith('#') or '=' not in linha:
            continue
        chave, valor = linha.split('=', 1)
        chave = chave.strip()
        if chave in ('MONGODB_URI', 'MONGODB_DB'):
            os.environ.setdefault(chave, valor.strip().strip('"').strip("'"))
