# Cenário de Mutação

## Funcionalidade analisada

Validação do campo usuário.

Código original:

```python
usuario: str = Field(min_length=1)
```

Mutação simulada:

```python
usuario: str = Field(min_length=0)
```

## Problema gerado

O sistema passaria a aceitar usuários vazios.

## Teste responsável pela detecção

test_usuario_vazio()

## Resultado esperado

Caso a mutação seja aplicada, o teste falha, demonstrando que o comportamento incorreto foi detectado.
