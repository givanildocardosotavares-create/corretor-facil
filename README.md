# Corretor Fácil

Sistema de gerenciamento para corretor autônomo de imóveis, feito em Python e executado pelo terminal. Projeto avaliativo da disciplina Coding (Uninassau, ADS).

## Autores

- Givanildo Cardoso Tavares
- Breno Victor Duarte Ferraz

## Objetivo

Ajudar um corretor autônomo a organizar seus clientes e seus imóveis, com cadastro, consulta, alteração e exclusão (CRUD) e relatórios simples.

## Funcionalidades

- **Clientes:** cadastrar, listar, consultar, alterar e excluir (tipos: comprador, locatário e proprietário).
- **Imóveis:** cadastrar, listar, consultar, alterar e excluir (casa, apartamento ou terreno; venda ou aluguel; status disponível, negociando ou vendido).
- **Relatórios:** imóveis disponíveis, resumo por status (quantidade e valor total) e imóveis por proprietário.

## Regras de negócio

- O CPF é o identificador (ID) do cliente: deve ser válido (11 dígitos), não pode se repetir e não pode ser alterado.
- O e-mail do cliente deve ter formato válido.
- Campos de texto obrigatórios não podem ficar vazios.
- O valor do imóvel deve ser maior que zero.
- Só clientes do tipo proprietário podem ter imóveis.
- Um cliente que possui imóveis não pode ser excluído.
- Imóvel vendido não pode ser alterado.
- Toda exclusão pede confirmação.

## Como executar

1. Instale o Python 3.
2. Clone o repositório: `git clone https://github.com/givanildocardosotavares-create/corretor-facil.git`
3. Entre na pasta: `cd corretor-facil`
4. Execute: `python app.py`

Os dados ficam apenas em memória (listas Python) e são perdidos ao encerrar o programa.

## Organização do código

- `app.py`: menu principal e ponto de entrada.
- `clientes.py`: CRUD de clientes.
- `imoveis.py`: CRUD de imóveis e regras de negócio.
- `relatorios.py`: relatórios.
- `utils.py`: funções de leitura e validação de dados (texto, inteiro, valor e confirmação).
- `PROMPTS_IA.md`: prompts de IA usados no desenvolvimento.

## Uso de IA

Utilizamos o **Claude** (Anthropic) como ferramenta de apoio no desenvolvimento: para definir o tema e a estrutura do projeto, gerar o código base dos módulos, orientar o uso de Git e GitHub (branches, commits e Pull Requests) e corrigir erros durante os testes. Todo o código foi testado no terminal e revisado pelos integrantes do grupo, que sabem explicar seu funcionamento. Os prompts usados estão em `PROMPTS_IA.md`.

## Vídeo explicativo

https://youtu.be/bskL4Lqbdzs

## Desenvolvimento colaborativo

O projeto foi feito com branches por funcionalidade, commits e Pull Requests no GitHub.