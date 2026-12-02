
# Almoxarifado - Ana Silva

**Instituição:** SENAI Otacílio Costa

**Docente:** Cristina Stanck

**Curso:** Técnico - Programação de Aplicativos

**Situação de Aprendizagem:** Controle de Estoque

## Sobre o projeto

O projeto Almoxarifado é um sistema desenvolvido em Python que permite controlar produtos, movimentações de estoque, usuários e solicitações de compra por meio de uma API desenvolvida com FastAPI.

## Estrutura do projeto

- **api/**: autenticação, dependências e tratamento de erros.
- **usuarios/**: cadastro, login e controle de permissões.
- **produtos/**: cadastro de produtos e movimentações de estoque.
- **solicitacoes/**: criação, aprovação e acompanhamento de solicitações.
- **testes/**: testes automatizados da API.
- **main.py**: arquivo principal que conecta as rotas.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- HTTPX
- Git e GitHub

## Como instalar

Abra o terminal na pasta do projeto e execute:

```bash
pip install -r requirements.txt
```

## Como iniciar a API

Execute:

```bash
uvicorn main:app --reload
```

Acesse a documentação da API:

http://localhost:8000/docs

## Como executar os testes

Execute:

```bash
python -m testes.teste_api
```

## Usuários para teste

| Nome | Matrícula | Senha |
|---|---|---|
| Ana Souza | 1001 | senai123 |
| Bruno Lima | 1002 | senai123 |
| Carla Mendes | 1003 | senai123 |
| Diego Rocha | 1004 | senai123 |

## Funcionalidades

- Login e autenticação por token.
- Consulta de produtos.
- Entrada de produtos no estoque.
- Saída de produtos do estoque.
- Abertura de solicitações de compra.
- Aprovação de solicitações.
- Acompanhamento de pedidos.

---
Desenvolvido como atividade avaliativa da disciplina de Programação de Aplicativos.
