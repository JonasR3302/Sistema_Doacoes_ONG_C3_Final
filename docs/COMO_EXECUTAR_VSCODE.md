# Abrir e executar a C3 pelo VS Code

1. Baixe/clon​e o repositório e **abra a pasta interna `Sistema_Doacoes_ONG_C3`** (a pasta com `executar.py`, `src` e `requirements.txt`) no VS Code.
2. Tenha Python 3 instalado e a extensão **Python** da Microsoft. Pode usar o Python padrão `/bin/python3` no Ubuntu: o inicializador **cria `.venv` automaticamente** na pasta do projeto e executa o programa dentro dele; não é necessário selecionar manualmente um ambiente pré-existente.
3. **Inicie o MongoDB antes de clicar em Executar**. Na VM da FAESA, use o serviço Docker Compose fornecido pelo professor. Na primeira execução pode ser necessário internet para o VS Code/launcher instalar o PyMongo.
4. Abra `executar.py` e clique em **Run Python File ▶**, ou pressione **F5** e selecione `C3 - Iniciar sistema ONG (MongoDB)`.
5. Na **primeira execução**, informe servidor, porta, usuário, senha e banco de autenticação do MongoDB conforme o ambiente usado. Uma configuração `.env` local será criada automaticamente. Depois, basta clicar em **Executar** novamente, com o servidor ligado.

O arquivo `.env` contém credenciais, **não é enviado ao GitHub**. O projeto só usa MongoDB na operação normal; a migração Oracle→MongoDB é opcional e separada.

## O que é automático

- Dependências Python: cria `.venv` local automaticamente, instala `requirements.txt` dentro dele na primeira execução e quando o arquivo mudar; não modifica os pacotes do Python do sistema (Ubuntu 24.04/PEP 668)
- Conexão: carrega `.env` local automaticamente; ou solicita dados apenas no primeiro acesso
- Coleções: cria as que faltam, sem apagar documentos já existentes
- Inicia o menu com splash e contagem de documentos

## Limites

O MongoDB precisa já estar executando e acessível. Em outro computador, o professor precisará informar as **próprias credenciais de conexão** na primeira execução. O programa não inicia o Docker automaticamente e não transporta dados do MongoDB pelo GitHub.

## Teste como o professor (cópia nova)

1. Baixe o ZIP do GitHub, extraia e abra a pasta que contém `executar.py` no VS Code.
2. Selecione Python 3 do sistema, abra `executar.py` e clique em ▶. O programa cria `.venv` e instala PyMongo ali automaticamente (internet necessária na primeira vez).
3. Com MongoDB já ligado, forneça servidor, usuário, senha e banco de autenticação na primeira execução. O arquivo `.env` é local e ignorado pelo Git.
4. Nas próximas vezes, basta ligar o MongoDB e clicar em ▶.

Não utilize `pip install --break-system-packages`. Se a VM não tiver o módulo `venv`, será preciso instalá-lo uma vez pelo administrador da VM.
