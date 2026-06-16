# CASE 9 - API de Chat em Tempo Real com FastAPI

## Sobre o Projeto

Este projeto foi desenvolvido para a disciplina de Qualidade de Software com o objetivo de construir uma API de Chat em Tempo Real utilizando FastAPI.

Nesta primeira entrega foi implementada a estrutura inicial da aplicação, incluindo endpoints REST, validação de dados com Pydantic, testes unitários e integração contínua básica.

---

## Objetivos

* Criar uma API utilizando FastAPI.
* Implementar rotas para comunicação da aplicação.
* Utilizar Pydantic para validação de dados.
* Criar testes automatizados com Pytest.
* Configurar um pipeline básico de integração contínua.
* Preparar a base para futuras implementações com WebSocket.

---

## Tecnologias Utilizadas

* Python 3.13
* FastAPI
* Uvicorn
* Pydantic
* Pytest
* Git
* GitHub
* GitHub Actions

---

## Estrutura do Projeto

```text
chat-api/
│
├── app/
│   ├── main.py
│   ├── models.py
│   └── routes.py
│
├── tests/
│   └── test_chat.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Claracastr/CASE-9-API-CHAT.git
```

### 2. Acessar a pasta do projeto

```bash
cd CASE-9-API-CHAT
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação

```bash
python -m uvicorn app.main:app --reload
```

A aplicação ficará disponível em:

```text
http://127.0.0.1:8000
```

---

## Documentação

Após iniciar o servidor, a documentação interativa pode ser acessada em:

```text
http://127.0.0.1:8000/docs
```

A especificação OpenAPI pode ser acessada em:

```text
http://127.0.0.1:8000/openapi.json
```

---

## Endpoints Disponíveis

### GET /

Retorna uma mensagem indicando que a API está online.

Resposta:

```json
{
  "mensagem": "API de Chat Online"
}
```

### GET /status

Verifica o status da aplicação.

Resposta:

```json
{
  "status": "online"
}
```

### POST /mensagem

Recebe uma mensagem enviada pelo usuário.

Exemplo de requisição:

```json
{
  "usuario": "Clara",
  "mensagem": "Olá!"
}
```

Resposta:

```json
{
  "usuario": "Clara",
  "mensagem": "Olá!"
}
```

---

## Testes Automatizados

Para executar os testes:

```bash
python -m pytest
```

Os testes implementados verificam:

* Funcionamento da rota inicial.
* Funcionamento da rota de status.
* Envio de mensagens via endpoint POST.

---

## Integração Contínua

O projeto possui uma configuração básica do GitHub Actions para execução automática dos testes a cada push ou pull request.

Arquivo de configuração:

```text
.github/workflows/ci.yml
```

---

## Próximas Etapas

Nas próximas entregas serão implementados:

* Comunicação em tempo real utilizando WebSocket.
* Broadcast de mensagens para múltiplos clientes.
* Testes de integração para WebSocket.
* Métricas e observabilidade.
* Integração com Redis para escalabilidade.

---

## Autora

Clara Castro Santos
Maria Eduarda Aguiar

Curso de Engenharia de Software.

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

### Testes Mock

* Simulação de API externa

### Testes WebSocket

* Comunicação em tempo real

### Testes E2E

* Fluxo completo da aplicação
