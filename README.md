# EXECUÇÃO RÁPIDA NO VS CODE (RECOMENDADO)

1. Abra esta pasta (`Sistema_Doacoes_ONG_C3`) no VS Code com a extensão Python instalada.
2. Com o MongoDB em execução, abra **`executar.py`** e clique no botão **▶ Run Python File**, ou use **F5** e escolha **C3 - Iniciar sistema ONG (MongoDB)**.
3. Na primeira execução, informe as credenciais do seu MongoDB. Elas ficam apenas em `.env` (ignorado pelo Git). Nas seguintes, basta clicar em ▶ novamente.

O inicializador cria automaticamente um **`.venv` dentro da pasta do projeto**, instala `requirements.txt` ali (internet na primeira instalação), prepara as coleções sem excluir dados e abre o menu. Não tenta instalar pacotes no Python protegido do Ubuntu 24.04. O servidor MongoDB deve estar ligado.

Veja também [`docs/COMO_EXECUTAR_VSCODE.md`](docs/COMO_EXECUTAR_VSCODE.md).

---

# Sistema de Doações para ONG — C3 (MongoDB)

**Disciplina:** Banco de Dados — professor Howard Roatti — 2026/2  
**Integrantes:** Jonas Rodrigues da Silva, Shayanne Duarte da Costa e Valeria Leonidio Silva.

Este é um **projeto novo para a C3**, reaproveitando o tema da C2. A aplicação
agora usa **MongoDB (NoSQL)** no lugar de consultas SQL para o CRUD e os relatórios.
O uso normal do programa **não depende do Oracle**.

> Importante: para quem reutiliza o trabalho da C2, o edital C3 (item 4)
> também exige um **script que leia todas as tabelas Oracle e migre para coleções
> MongoDB**. O script está incluído, mas não foi executado com Oracle real.

## Requisitos atendidos pelo código

- Três coleções relacionadas: `doador`, `campanha`, `doacao` (mínimo do edital: duas).
- Identificadores inteiros `_id`, conservando a correspondência com as PKs Oracle.
- A coleção `doacao` possui `id_doador` e `id_campanha` para os relacionamentos;
  referências conferidas pelo programa ao inserir/atualizar e antes de remover pais.
- `valor` e `meta_valor` armazenados no BSON **Decimal128** (valor monetário),
  `data_doacao` como data BSON e demais atributos como texto.
- Menu de relatórios, inserir, remover, atualizar, listar e sair, com submenus.
- Splash com integrantes e **quantidade de documentos nas três coleções**.
- Remoções com confirmação; registros vinculados são protegidos contra exclusão.
- Atualizações exibem o documento atualizado.
- Relatório agregado de doações por doador com **`$group` + `$sum`**.
- Relatório de histórico utilizando **`$lookup`** de doador e campanha.
- Relatório de valor e porcentagem da meta por campanha com agrupamento.
- Diagrama **relacional**, como o edital exige mesmo para MongoDB.
- Script para criar coleções e índices, mais migração Oracle → MongoDB.

## Estrutura resumida

```text
Sistema_Doacoes_ONG_C3/
├── executar.py                    # abra e clique em ▶ no VS Code
├── README.md
├── PROMPTS.md
├── requirements.txt                # C3: pymongo
├── requirements-migracao.txt       # opcional: Oracle -> MongoDB
├── compose.yaml                    # opcional: servidor MongoDB em Docker
├── .env.example
├── src/
│   ├── main.py                     # splash, menu e submenus
│   ├── controller/                 # validações e operações para cada entidade
│   ├── model/                      # comandos MongoDB, relatórios, entidades OO
│   └── utils/conexao.py
├── scripts/
│   ├── criar_colecoes.py
│   ├── popular_exemplo.py
│   └── migrar_oracle_para_mongodb.py
├── diagrams/                      # diagrama relacional .pdf/.png/.mmd
├── docs/                          # roteiro da demonstração e testes
├── tests/                         # testes locais sem banco externo
└── c2_oracle/                      # SQL e documentação C2 (referência apenas)
```

## 1 — Preparar o MongoDB (Windows ou Linux)

1. Inicie **MongoDB Server** na máquina/VM (ou disponibilize MongoDB remoto).
   O programa não instala nem inicia automaticamente o serviço do banco.
   Como alternativa, se você tem Docker e a porta 27017 está livre, use
   `docker compose up -d` na raiz (arquivo `compose.yaml`). **Não execute**
   essa alternativa se a VM já tiver um MongoDB ativo na mesma porta.
2. Crie um terminal na **raiz do projeto**, onde está este README.
3. Use Python 3.10+ e instale a biblioteca:

```bash
python -m pip install -r requirements.txt
```

No Linux, use `python3` em vez de `python`, se necessário. Dependendo do sistema,
é recomendável usar um ambiente virtual (`python3 -m venv .venv`).

A conexão padrão é `mongodb://localhost:27017` e o banco `ong_doacoes_c3`.
É possível mudar usando variáveis de ambiente:

**Linux**
```bash
export MONGODB_URI='mongodb://localhost:27017'
export MONGODB_DB='ong_doacoes_c3'
```

**Windows PowerShell**
```powershell
$env:MONGODB_URI = 'mongodb://localhost:27017'
$env:MONGODB_DB = 'ong_doacoes_c3'
```

## 2 — Criar as coleções

Execute **na raiz**:

```bash
python -m scripts.criar_colecoes
```

Esse script cria, se necessário, as coleções `doador`, `campanha`, `doacao` e
índices (CPF único quando informado; links `id_doador`/`id_campanha`).
É seguro reexecutar: não apaga dados. O programa também prepara as coleções ao abrir.

**Não precisa configurar Oracle para usar a C3 agora.**

## 3 — Iniciar e testar o sistema

```bash
python -m src.main
```

**No VS Code (recomendado):** abra a pasta com `executar.py`, clique nele e use **▶ Run Python File**. Na primeira execução o inicializador cria `.venv`, instala dependências e solicita a conexão. Não execute `src/main.py` diretamente, pois os imports `from src...` exigem execução como módulo.

O menu exibe:

```text
1 - Relatórios
2 - Inserir registros
3 - Remover registros
4 - Atualizar registros
5 - Listar registros
0 - Sair
```

Crie um doador e uma campanha antes da primeira doação. Para editar ou excluir,
selecione o ID mostrado nas listagens. Para remover um doador ou campanha que
possui doações, transfira/exclua as doações primeiro: MongoDB não impõe FKs,
portanto o programa faz essas verificações.

### Dados demonstrativos opcionais — sem Oracle

Se o banco C3 estiver **completamente vazio**, pode carregar dados **fictícios**:

```bash
python -m scripts.popular_exemplo
```

Serão criados 2 doadores, 2 campanhas e 3 doações fictícias, sem consultar o Oracle.
Não use esses dados como se fossem migração real da C2. Se houver algum documento
no banco, o script se recusa a inserir exemplos.

## 4 — Migrar dados Oracle da C2 (depois, quando estiver disponível)

**Etapa do item 4 do edital C3: incluída, mas NÃO TESTADA com Oracle real.**
O código lê todas as três tabelas de sua C2, cria as coleções MongoDB
correspondentes e copia documentos conservando os IDs e os relacionamentos.
O script **apenas consulta** o Oracle e não apaga suas tabelas.

1. Garanta que o Oracle C2 esteja acessível e contenha `DOADOR`, `CAMPANHA`
   e `DOACAO` (com `id_campanha`). Para banco C2 antigo sem campanha, consulte
   `c2_oracle/sql/migrar_campanhas.sql` **antes**, após backup.
2. Instale o driver Oracle:

```bash
python -m pip install -r requirements-migracao.txt
```

3. Configure as credenciais no terminal (não registre senha em GitHub):

**Linux**
```bash
export ORACLE_USER='seu_usuario'
export ORACLE_PASSWORD='sua_senha'
export ORACLE_DSN='localhost:1521/XEPDB1'
```

**Windows PowerShell**
```powershell
$env:ORACLE_USER = 'seu_usuario'
$env:ORACLE_PASSWORD = 'sua_senha'
$env:ORACLE_DSN = 'localhost:1521/XEPDB1'
```

4. Confira acesso e contagens sem copiar os registros:

```bash
python -m scripts.migrar_oracle_para_mongodb --simular
```

5. Execute a migração, após confirmar a base de destino:

```bash
python -m scripts.migrar_oracle_para_mongodb
```

Reexecuções **não sobrescrevem** IDs já presentes no MongoDB; colisões são
informadas para revisão manual. **Use preferencialmente um banco MongoDB vazio**
para migração. Sem Oracle acessível agora, esta etapa fica pendente; para testar
os menus, use os dados demonstrativos ou cadastre registros manualmente.

## 5 — Testes e relatório de execução

```bash
python -m unittest discover -s tests -v
```

Testes locais simulam o acesso MongoDB e validam estruturas, relacionamentos,
CRUD, migração de dados em memória e pipeline de relatórios. **Eles NÃO
substituem testes com MongoDB real**, nem validam Oracle/transferência real.
Acesse `docs/GUIA_TESTE_C3.md` para a sequência de verificação na VM e
`docs/ROTEIRO_VIDEO_C3.md` para a apresentação.

## 6 — Entrega da C3 (atenção)

O edital requer:

- **NOVO repositório GitHub** (diferente do projeto C2), com todos os scripts,
  diagrama, código-fonte organizado, vídeo demonstrando **esta** versão e README Linux.
- Link para esse GitHub no AVA e **relatório com nomes dos integrantes e
  contribuições reais**. Se alguém não contribuiu, informar conforme o edital.
- A interface pode ser por console; não é obrigatória tela gráfica.

Os vídeos antigos da C2 **não demonstram a C3**; grave e publique um novo vídeo.
Mais detalhes em `docs/CHECKLIST_ENTREGA_C3.md`.

**Registro de auxílio por IA:** ver `PROMPTS.md`. A equipe deve entender,
revisar e executar o projeto antes da entrega.
