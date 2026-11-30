# Registro de uso de IA — PROMPTS.md

## Objetivo
Organizar a implementação inicial do Sistema de Doações para ONG conforme o edital da disciplina Banco de Dados (2026/2).

## Prompt utilizado
"Crie um projeto simples em Python para um Sistema de Doações para ONG conectado ao Oracle, com duas tabelas relacionadas (DOADOR e DOACAO), script SQL, diagrama relacional, CRUD de inserir/atualizar/remover, splash screen com contagem de registros, relatório agregado com SUM/GROUP BY e relatório com JOIN, instruções de execução Linux, README e roteiro de demonstração. Mantenha o código simples e organizado em modelos, controladores e utilitário de conexão. Não use ORM."

## O que foi produzido com auxílio de IA
- Estrutura inicial de diretórios e arquivos.
- Script SQL e diagrama relacional.
- Implementação inicial de menus, operações CRUD e relatórios.
- Documentação de execução e roteiro para vídeo.

## O que precisa ser revisado pelo(s) integrante(s)
- Conferir a conexão no ambiente Oracle da máquina virtual.
- Preencher os nomes reais dos integrantes em `src/main.py`.
- Executar o script SQL e testar cada menu no Oracle.
- Corrigir qualquer ajuste exigido pelo ambiente da VM.
- Gravar o vídeo real de demonstração e publicar o projeto no GitHub.
- O código foi gerado como ponto de partida; a equipe deve compreender, revisar e assumir a entrega.

## Revisão assistida por IA (17/11/2026)

Solicitação de revisão: corrigir a aplicação seguindo o feedback do professor de
13/11/2026, alinhar imports/nomes de controllers e models, remover referências
incompatíveis a CAMPANHA, tornar o CRUD e os relatórios executáveis de acordo
com o DDL de DOADOR/DOACAO, organizar a raiz do projeto, documentar e testar.

A revisão produziu controllers, models, instruções de conexão e testes locais.
Não houve teste no Oracle real da VM neste ambiente; a equipe precisa validar
conexão, DDL e menus na máquina virtual antes da entrega.

## Complemento da revisão — CAMPANHA obrigatória no projeto (17/11/2026)

**Solicitação adicional do grupo:** "sobre a campanha, precisa ter a campanha no projeto".
A equipe solicitou manter a entidade CAMPANHA, originalmente presente em alguns
models/controllers mas ausente do DDL.

**Revisão feita com auxílio de IA:** adicionar CAMPANHA com CRUD, meta de arrecadação,
sequência Oracle e chave estrangeira obrigatória em DOACAO; incluir vínculo no menu,
SQL de migração para base antiga, relatório por campanha, atualização dos diagramas,
README e testes locais. Os textos anteriores desta página registram a evolução
histórica do projeto, inclusive decisões anteriores posteriormente revertidas.

**Pendência:** executar os scripts e testar o CRUD realmente conectado ao Oracle
na VM; os testes locais usam uma simulação SQLite e não substituem esta etapa.

## Adaptação para o edital C3 — MongoDB (17/11/2026)

Solicitação do grupo: "agr preciso adpt-lo a c3 nao vou testar o banco da oracle por enquanto. conforme pdf anexo".

Foi utilizado o edital `C3_Edital_Desenvolvimento_Banco_Não_Relacional_-_Valor_8_Pontos_-_Grupo(1).pdf`
para adaptar a versão corrigida com CAMPANHA para MongoDB e acrescentar:

- criação das três coleções e índices no MongoDB, com IDs correspondentes à C2;
- models/controllers executando comandos MongoDB nativos por PyMongo;
- relatórios com `$lookup`, `$group`, `$sum`;
- splash com contagens, menus e listagens de três entidades;
- script independente Oracle → MongoDB para a exigência de reaproveitamento da C2;
- dados fictícios opcionais, testes simulados, documentação Linux e roteiro de vídeo.

**Atenção:** esta adaptação foi elaborada com auxílio de IA; a execução com
MongoDB e Oracle reais não foi testada neste ambiente. O grupo deve revisar o
código, verificar os resultados na VM, executar a migração quando possível e
registrar somente contribuições efetivamente realizadas por cada integrante.
