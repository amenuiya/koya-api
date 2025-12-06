# Koya API

Uma API RESTful simples para registrar categorias, gastos, entradas e orçamentos pessoais, com documentação OpenAPI/Swagger embutida.

## Features principais

- CRUD completo para `categorias`, `gastos`, `entradas` e `orcamentos`.
- Validação e serialização com schemas baseados em Pydantic.
- Interface Swagger automática (`/openapi/swagger`), ideal para testes rápidos.
- Armazenamento persistente em SQLite (arquivo em `database/db.sqlite3`).

## Tecnologias

- Python 3.11+ (ou 3.10 compatível).
- Flask + `flask-openapi3` para rotas tipadas e docs.
- SQLAlchemy ORM para acesso ao banco.
- `flask-cors` para liberar requisições de qualquer origem.
- Pydantic para schemas de entrada/saída.

## Pré-requisitos

1. Ter Python 3 instalado (recomenda-se 3.11).
2. Git (opcional, caso clone o repositório).

## Configuração local

```bash
python3 -m venv venv         # criar ambiente virtual
source venv/bin/activate     # ativar (zsh/bash)
pip3 install -r requirements.txt
```

> O projeto já inclui `database/db.sqlite3`. Caso precise recriá-lo, remova o arquivo e o aplicativo irá gerar um novo na primeira execução.

## Executando a API

```bash
python3 app.py
```

- O servidor roda por padrão em `http://localhost:5001`.
- A documentação interativa Swagger fica disponível em `http://localhost:5001/openapi/swagger`.

## Endpoints principais

### Categorias
- `POST /categorias` — adiciona uma categoria (`CategoriaSchema`).
- `GET /categorias` — lista categorias (`ListaCategoriasSchema`).
- `PUT /categorias` — atualiza categoria (`CategoriaUpdateSchema`).
- `DELETE /categorias` — remove categoria (`CategoriaDeleteSchema`).

### Gastos
- `POST /gastos` — cria gasto (`GastoSchema`).
- `GET /gastos` — lista gastos com filtros de dia/mês/ano (`GastoQuerySchema`).
- `PUT /gastos` — atualiza gasto (`GastoUpdateSchema`).
- `DELETE /gastos` — remove gasto (`GastoDeleteSchema`).

### Entradas
- `POST /entradas` — cria entrada (`EntradaSchema`).
- `GET /entradas` — lista todas as entradas (`ListaEntradasSchema`).
- `PUT /entradas` — atualiza entrada (`EntradaUpdateSchema`).
- `DELETE /entradas` — remove entrada (`EntradaDeleteSchema`).

### Orçamentos
- `POST /orcamentos` — adiciona um orçamento (`OrcamentoSchema`).
- `GET /orcamentos` — lista orçamentos (`ListaOrcamentoSchema`).
- `PUT /orcamentos` — atualiza (`OrcamentoUpdateSchema`).
- `DELETE /orcamentos` — exclui (`OrcamentoDeleteSchema`).

## Banco de dados

- Arquivo SQLite em `database/db.sqlite3`.
- Modelos definidos em `model/` e os schemas em `schemas/`.
- A sessão do SQLAlchemy é instanciada em `model/__init__.py`.

## Contribuições

1. Abra uma issue descrevendo o cenário.
2. Crie um branch com `git checkout -b feature/nome-curto`.
3. Adicione testes/fix e garanta que o app roda localmente.
4. Faça um pull request com uma descrição clara das mudanças.

## Observações

- Nenhuma suíte de testes automatizada está configurada até o momento.
- O projeto ainda não define licença; use conforme acordado com o mantenedor.
