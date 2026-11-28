# Uso de IA no desenvolvimento

**Ferramenta utilizada:** Claude (Anthropic)

Todo o código gerado com apoio da IA foi testado no terminal e revisado pelos integrantes do grupo.

## Prompt 1: Planejamento do projeto

**Prompt:** "Analise o PDF do projeto avaliativo de Coding e monte um roteiro de execução para uma dupla, com etapas, prioridades e cronograma até o prazo de entrega, considerando os critérios de avaliação."
**Objetivo:** Entender os requisitos e organizar o trabalho antes de começar.
**Resultado:** Roteiro com as etapas (grupo, tema, repositório, planejamento, código, GitHub, README, prompts de IA e vídeo) e cronograma por dia.

## Prompt 2: Definição do tema e das regras de negócio

**Prompt:** "Proponha a modelagem de um sistema em Python para um corretor autônomo de imóveis: duas entidades com seus campos, de 5 a 7 regras de negócio coerentes e a divisão do código em módulos. Os dados devem ficar apenas em listas, sem arquivos ou banco de dados."
**Objetivo:** Definir o escopo do sistema dentro das restrições do enunciado.
**Resultado:** Entidades Clientes e Imóveis, regras de negócio (CPF como identificador único, só proprietário possui imóvel, imóvel vendido não pode ser alterado, cliente com imóvel não pode ser excluído) e a estrutura app.py, clientes.py, imoveis.py, relatorios.py e utils.py.

## Prompt 3: Geração do código dos módulos

**Prompt:** "Implemente em Python, com funções e listas de dicionários, o CRUD de clientes e de imóveis com menus no terminal, validações de entrada reutilizáveis em um módulo utils.py e um módulo de relatórios (imóveis disponíveis, resumo por status e imóveis por proprietário)."
**Objetivo:** Gerar o código base do sistema de forma organizada e modular.
**Resultado:** Os arquivos utils.py, clientes.py, imoveis.py, relatorios.py e app.py, testados no terminal e ajustados pelo grupo.

## Prompt 4: Git, GitHub e correção de erros

**Prompt:** "Oriente passo a passo o uso de Git e GitHub em dupla (clone, branches por funcionalidade, commits, push e Pull Requests) e explique como resolver os erros que aparecerem no terminal."
**Objetivo:** Aplicar o desenvolvimento colaborativo exigido no projeto, mesmo sem experiência prévia.
**Resultado:** Repositório com branches e Pull Requests dos dois integrantes, além de correções como a criação do .gitignore para remover a pasta __pycache__.
