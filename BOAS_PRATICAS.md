# Boas Práticas Implementadas

Este documento descreve as boas práticas de software e design de sistemas aplicadas no projeto.

## =Ë Índice

- [Segurança](#-segurança)
- [Arquitetura](#-arquitetura)
- [Validação de Dados](#-validação-de-dados)
- [Tratamento de Erros](#-tratamento-de-erros)
- [Documentação](#-documentação)
- [Qualidade de Código](#-qualidade-de-código)
- [Testes](#-testes)

---

## = Segurança

### 1. Configurações Sensíveis em Variáveis de Ambiente

**Problema Anterior:**
- Secret key do JWT hardcoded no código
- CORS configurado para aceitar todas as origens

**Solução Implementada:**
- Criado [src/config.py](src/config.py) com `pydantic-settings` para gerenciar configurações
- Todas as configurações sensíveis movidas para variáveis de ambiente
- Arquivo [.env.example](.env.example) criado como template

**Arquivos modificados:**
- [src/config.py](src/config.py)
- [src/security.py](src/security.py)
- [src/main.py](src/main.py)

**Benefícios:**
- Maior segurança em produção
- Facilita deployment em diferentes ambientes
- Segue o princípio dos 12 fatores

### 2. Tratamento de Exceções JWT

**Melhorias:**
- Captura específica de `jwt.PyJWTError` em [src/security.py:67](src/security.py#L67)
- Logging de tentativas de autenticação falhadas
- Mensagens de erro claras e seguras

---

## <× Arquitetura

### 1. Repository Pattern

**Problema Anterior:**
- Lógica de acesso a dados misturada com regras de negócio
- Dificulta testes unitários
- Acoplamento alto com o banco de dados

**Solução Implementada:**
- Criada camada de repositórios em [src/repositories/](src/repositories/)
- [AccountRepository](src/repositories/account.py): operações de conta
- [TransactionRepository](src/repositories/transaction.py): operações de transação

**Estrutura em Camadas:**
```
Controllers (HTTP) ’ Services (Regras de Negócio) ’ Repositories (Acesso a Dados)
```

**Benefícios:**
- Separação de responsabilidades (SRP)
- Facilita testes com mocks
- Permite trocar implementação de banco sem afetar regras de negócio
- Código mais limpo e manutenível

### 2. Injeção de Dependências

**Implementação:**
- Services recebem repositories via construtor
- Permite fácil substituição para testes
- Exemplo em [src/services/transaction.py:16-27](src/services/transaction.py#L16-L27)

---

##  Validação de Dados

### 1. Schemas Pydantic Aprimorados

**Melhorias em [src/schemas/account.py](src/schemas/account.py):**
- `PositiveInt` para user_id (garante valores positivos)
- `Field` com validadores (`ge=0.0`) para balance
- Descrições detalhadas para documentação automática
- Exemplos para OpenAPI

**Melhorias em [src/schemas/transaction.py](src/schemas/transaction.py):**
- Validação `gt=0` para amount (deve ser > 0)
- Uso de `model_config` ao invés de `Config` (Pydantic v2)
- Múltiplos exemplos para documentação

**Benefícios:**
- Validação automática antes de chegar ao controller
- Erros claros e informativos (422 Unprocessable Entity)
- Documentação OpenAPI mais rica

### 2. Validação de Regras de Negócio

**Implementado em [src/services/transaction.py](src/services/transaction.py):**
- Verifica se conta existe antes de criar transação
- Valida saldo suficiente para saques
- Cálculo de novo saldo com validação

---

## =¨ Tratamento de Erros

### 1. Exceções Customizadas

**Criadas em [src/exceptions.py](src/exceptions.py):**

#### `AccountNotFoundError`
- Armazena account_id
- Mensagem clara e informativa
- HTTP 404

#### `InsufficientBalanceError`
- Extends `BusinessError`
- Armazena valores de saldo disponível e solicitado
- Mensagem detalhada para logs
- HTTP 409 Conflict

**Benefícios:**
- Erros específicos para cada situação
- Facilita debugging
- Respostas HTTP apropriadas

### 2. Exception Handlers Globais

**Implementado em [src/main.py:70-77](src/main.py#L70-L77):**
- Captura exceções customizadas
- Retorna respostas JSON padronizadas
- Códigos HTTP apropriados

---

## =Ö Documentação

### 1. Documentação OpenAPI Completa

**Controllers documentados:**

#### [src/controllers/account.py](src/controllers/account.py)
- `summary`, `description` e `response_description` em cada endpoint
- Docstrings detalhadas
- Query parameters com validação e descrição
- Exemplos de uso

#### [src/controllers/transaction.py](src/controllers/transaction.py)
- Documentação de validações
- Explicação de códigos de erro
- Exemplos de requests

#### [src/controllers/auth.py](src/controllers/auth.py)
- Notas de segurança
- Instruções de uso do token
- Avisos sobre autenticação simplificada

**Benefícios:**
- Documentação interativa via Swagger UI
- Auto-completar em IDEs
- Facilita integração com frontend

### 2. Docstrings em Código

**Padrão aplicado:**
- Docstrings em todas as classes e métodos
- Formato Google Style
- Descrição de parâmetros e retornos
- Exceções documentadas

**Exemplos:**
- [src/repositories/account.py](src/repositories/account.py)
- [src/services/transaction.py](src/services/transaction.py)

---

## <¯ Qualidade de Código

### 1. Logging Estruturado

**Implementado em [src/logger.py](src/logger.py):**
- Logger configurável por ambiente
- Formato padronizado
- Diferentes níveis (DEBUG, INFO, WARNING)

**Uso em [src/services/transaction.py](src/services/transaction.py):**
- Log de todas as operações
- Log de erros de validação
- Log de transações bem-sucedidas

**Benefícios:**
- Facilita debugging em produção
- Auditoria de operações
- Monitoramento de erros

### 2. Type Hints

**Aplicado em todo o código:**
```python
async def find_by_id(self, account_id: int) -> Record | None:
```

**Benefícios:**
- Melhor autocomplete em IDEs
- Detecção de erros em tempo de desenvolvimento
- Documentação implícita

### 3. Ferramentas de Qualidade

**Configurado em [pyproject.toml](pyproject.toml):**

#### Ruff (Linter)
- Line length: 120
- Regras: E, F, W, I, N, UP
- Verifica imports, naming conventions, etc.

#### Black (Formatter)
- Line length: 120
- Target: Python 3.11
- Formatação automática

#### MyPy (Type Checker)
- Verifica type hints
- Detecta erros de tipo

---

## >ê Testes

### 1. Estrutura de Testes

**Criado:**
- Diretório [tests/](tests/)
- Exemplo em [tests/test_transactions.py](tests/test_transactions.py)

### 2. Testes Unitários com Mocks

**Exemplo implementado:**
- Testes do `TransactionService`
- Uso de `AsyncMock` para repositories
- Fixtures pytest para reutilização
- Testes de casos de sucesso e erro

**Casos cobertos:**
- Depósito bem-sucedido
- Saque bem-sucedido
- Saque com saldo insuficiente
- Transação em conta inexistente

### 3. Configuração de Testes

**Em [pyproject.toml](pyproject.toml):**
```toml
[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
addopts = "--cov=src --cov-report=term-missing --cov-report=html"
```

**Dependências:**
- pytest
- pytest-asyncio
- pytest-cov (cobertura)
- httpx (testes de integração)

---

## =Ê Métricas de Qualidade

### Antes vs Depois

| Aspecto | Antes | Depois |
|---------|-------|--------|
| Segurança | Secret hardcoded | Variáveis de ambiente |
| Arquitetura | Lógica misturada | Repository Pattern |
| Validação | Básica | Completa com Pydantic v2 |
| Erros | Genéricos | Exceções customizadas |
| Documentação | Mínima | OpenAPI completa |
| Testes | Nenhum | Estrutura com exemplos |
| Logging | Nenhum | Estruturado |

---

## =€ Próximos Passos (Sugestões)

### Segurança
- [ ] Implementar autenticação real com hash de senha
- [ ] Adicionar rate limiting
- [ ] Implementar refresh tokens
- [ ] Adicionar HTTPS em produção

### Funcionalidades
- [ ] Implementar transferências entre contas
- [ ] Adicionar limite de saque diário
- [ ] Histórico de transações com filtros
- [ ] Relatórios de transações

### Testes
- [ ] Aumentar cobertura para 80%+
- [ ] Adicionar testes de integração
- [ ] Adicionar testes end-to-end
- [ ] CI/CD com GitHub Actions

### Performance
- [ ] Implementar cache (Redis)
- [ ] Adicionar índices no banco
- [ ] Otimizar queries N+1
- [ ] Implementar paginação cursor-based

### Observabilidade
- [ ] Integrar com Sentry para tracking de erros
- [ ] Adicionar métricas (Prometheus)
- [ ] Implementar tracing distribuído
- [ ] Dashboard de monitoramento

---

## =Ú Referências

- [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/)
- [Pydantic V2 Documentation](https://docs.pydantic.dev/latest/)
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)
- [12 Factor App](https://12factor.net/)
- [Clean Code Principles](https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882)
