# CASE 9 - API de Chat em Tempo Real com FastAPI

## Sobre o Projeto

Este projeto foi desenvolvido para a disciplina de Qualidade de Software com o objetivo de construir uma API de Chat em Tempo Real utilizando FastAPI.

Ao longo das entregas, a aplicação evoluiu de uma API simples para uma solução com persistência de dados, testes automatizados, comunicação em tempo real via WebSocket, observabilidade, métricas, Quality Gates e integração contínua.

---

## Problema do Case

Desenvolver uma API de chat capaz de:

* Receber mensagens de usuários.
* Armazenar mensagens em banco de dados.
* Consultar histórico de mensagens.
* Realizar comunicação em tempo real através de WebSockets.
* Garantir qualidade por meio de testes automatizados e pipeline CI/CD.

---

## Objetivos

* Desenvolver uma API REST utilizando FastAPI.
* Implementar comunicação em tempo real com WebSocket.
* Utilizar Pydantic para validação de dados.
* Persistir informações utilizando SQLite.
* Implementar testes automatizados.
* Aplicar testes unitários, integração, E2E e cenários de erro.
* Simular integrações externas utilizando mocks.
* Adicionar observabilidade através de logs, health checks e métricas.
* Implementar integração contínua utilizando GitHub Actions.
* Aplicar critérios de Quality Gate.

---

## Tecnologias Utilizadas

* Python 3.13
* FastAPI
* Uvicorn
* Pydantic
* SQLAlchemy
* SQLite
* Pytest
* Pytest-Cov
* WebSocket
* Git
* GitHub
* GitHub Actions

---

## Arquitetura da Solução

Cliente
↓
FastAPI
├── Endpoints REST
├── WebSocket
├── Banco SQLite
├── Logs
├── Métricas
└── Testes Automatizados

---

## Estrutura do Projeto

```text
CASE-9-API-CHAT/

app/
├── main.py
├── routes.py
├── models.py
├── database.py
├── models_db.py
├── moderation.py
├── websocket.py
├── logger.py
└── metrics.py

tests/
├── test_chat.py
├── test_integracao.py
├── test_erros.py
├── test_mock.py
├── test_websocket.py
├── test_e2e.py
├── test_health.py
└── test_metrics.py

docs/
├── relatorio_testes.md
└── mutacao.md

.github/
└── workflows/
    └── ci.yml

requirements.txt
README.md
chat.db
```

---

## Como Executar o Projeto

### Clonar o Repositório

```bash
git clone https://github.com/Claracastr/CASE-9-API-CHAT.git
```

### Entrar na Pasta

```bash
cd CASE-9-API-CHAT
```

### Instalar Dependências

```bash
pip install -r requirements.txt
```

### Executar a Aplicação

```bash
python -m uvicorn app.main:app --reload
```

Aplicação disponível em:

```text
http://127.0.0.1:8000
```

---

## Documentação Swagger

Documentação interativa:

```text
http://127.0.0.1:8000/docs
```

Especificação OpenAPI:

```text
http://127.0.0.1:8000/openapi.json
```

---

## Banco de Dados

O projeto utiliza SQLite para armazenamento das mensagens.

Arquivo gerado automaticamente:

```text
chat.db
```

Tabela principal:

```text
mensagens
```

---

## Endpoints Disponíveis

### GET /

Retorna mensagem inicial da API.

### GET /status

Verifica se a aplicação está online.

### GET /health

Endpoint de Health Check utilizado para monitoramento da aplicação.

Exemplo:

```json
{
  "status": "healthy",
  "database": "online"
}
```

### GET /metrics

Retorna métricas simples da aplicação.

Exemplo:

```json
{
  "total_mensagens": 10
}
```

### GET /mensagens

Retorna o histórico de mensagens armazenadas.

### POST /mensagem

Recebe e salva uma mensagem.

Exemplo:

```json
{
  "usuario": "Clara",
  "mensagem": "Olá!"
}
```

### WebSocket /ws

Canal de comunicação em tempo real.

---

## Observabilidade

### Health Check

Endpoint:

```text
GET /health
```

Utilizado para verificar a disponibilidade da aplicação.

### Logs

Logs estruturados registram eventos importantes da aplicação, como envio de mensagens.

Exemplo:

```text
INFO - Mensagem recebida de Clara
```

### Métricas

Endpoint:

```text
GET /metrics
```

Permite acompanhar contadores básicos da aplicação.

---

## Testes Automatizados

Para executar todos os testes:

```bash
python -m pytest -v
```

Para executar com cobertura:

```bash
python -m pytest --cov=app
```

---

## Cenários Testados

### Testes Unitários

* GET /
* GET /status
* POST /mensagem

### Testes de Integração

* Persistência de mensagens no banco
* Consulta do histórico

### Testes de Erro

* Usuário vazio
* Mensagem vazia
* Falha de API externa

### Testes Mock

* Simulação de API externa

### Testes WebSocket

* Comunicação em tempo real
* Conexão de clientes

### Testes E2E

* Fluxo completo da aplicação

### Testes de Observabilidade

* Endpoint /health
* Endpoint /metrics

---

## Teste de Mutação

Foi realizado o planejamento de um cenário de mutação.

Mutação simulada:

```python
min_length=1
```

para

```python
min_length=0
```

Objetivo:

Garantir que usuários vazios não sejam aceitos pelo sistema.

Teste responsável:

```text
test_usuario_vazio()
```

Bug evitado:

Cadastro de mensagens sem remetente.

---

## Integração Contínua (CI/CD)

O projeto utiliza GitHub Actions para execução automática dos testes.

Pipeline:

1. Checkout do código.
2. Instalação das dependências.
3. Execução dos testes.
4. Verificação da cobertura.
5. Aprovação ou reprovação da build.

Arquivo:

```text
.github/workflows/ci.yml
```

---

## Quality Gates

A aplicação só é aprovada quando:

* Todos os testes passam.
* A cobertura mínima é mantida.
* Não existem erros de execução na pipeline.

---

## Trade-off de Desenvolvimento

Foi escolhido SQLite como banco de dados.

Vantagens:

* Simplicidade.
* Facilidade de configuração.
* Ideal para ambiente acadêmico.

Desvantagens:

* Menor escalabilidade para muitos acessos simultâneos.

A decisão foi tomada considerando o escopo do projeto.

---

## Resultados Obtidos

* API REST funcional.
* Persistência em banco de dados.
* Comunicação em tempo real via WebSocket.
* Testes automatizados.
* Integração contínua.
* Observabilidade.
* Quality Gates.
* Cobertura de testes.
* Tratamento de falhas.

---

## Autoras

Clara Castro Santos

Maria Eduarda Aguiar

Curso de Engenharia de Software

Centro Universitário Católica do Tocantins
