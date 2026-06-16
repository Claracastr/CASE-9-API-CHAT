# Relatório dos Cenários Testados

## Testes Unitários

Rotas testadas:

* GET /
* GET /status
* POST /mensagem

Bug evitado:

Falha nas rotas principais da aplicação.

---

## Testes de Integração

Cenário:

Envio de mensagem e recuperação do histórico.

Bug evitado:

Mensagem enviada mas não persistida no banco.

---

## Testes de Erro

Cenários:

* Usuário vazio
* Mensagem vazia

Bug evitado:

Cadastro de dados inválidos.

---

## Testes de Mock

Cenário:

Integração com serviço externo de moderação.

Bug evitado:

Dependência direta de serviços externos durante os testes.

---

## Teste WebSocket

Cenário:

Envio e recebimento de mensagens.

Bug evitado:

Falhas na comunicação em tempo real.

---

## Teste E2E

Cenário:

Fluxo completo do sistema.

Bug evitado:

Funcionalidades funcionando isoladamente, mas falhando quando integradas.
