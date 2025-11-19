# Guia de Instalação e Execução

## =Ë Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

## =€ Instalação

### 1. Clone o repositório (se ainda não fez)

```bash
cd "caminho/do/projeto/desafio"
```

### 2. Instale as dependências

#### Opção A: Usando pip (Recomendado para Python 3.13)

```bash
pip install fastapi uvicorn pyjwt pydantic-settings sqlalchemy aiosqlite databases[aiosqlite] alembic
```

#### Opção B: Usando Poetry (Python 3.11 ou 3.12)

```bash
poetry install
```

### 3. Configure as variáveis de ambiente

Copie o arquivo `.env.example` para `.env`:

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Edite o arquivo `.env` e ajuste as configurações conforme necessário:

```env
DATABASE_URL=sqlite:///./test.db
ENVIRONMENT=development
JWT_SECRET_KEY=seu-secret-key-aqui-mudepara-producao
```

**IMPORTANTE:** Em produção, gere um secret key seguro:

```bash
# Usando openssl
openssl rand -hex 32

# Ou Python
python -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Execute as migrações do banco de dados

```bash
alembic upgrade head
```

## ¶ Executando a Aplicação

### Modo Desenvolvimento

```bash
uvicorn src.main:app --reload
```

A API estará disponível em: http://localhost:8000

### Modo Produção

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## =Ú Acessando a Documentação

Após iniciar o servidor, acesse:

- **Swagger UI**: http://localhost:8000/docs
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## >ê Executando Testes

### Instalar dependências de desenvolvimento

```bash
pip install pytest pytest-asyncio pytest-cov httpx
```

### Rodar os testes

```bash
pytest
```

### Com cobertura

```bash
pytest --cov=src --cov-report=html
```

Os relatórios serão gerados em `htmlcov/index.html`.

## = Verificando Qualidade do Código

### Linter (Ruff)

```bash
pip install ruff
ruff check src/
```

### Formatação (Black)

```bash
pip install black
black src/
```

### Type Checking (MyPy)

```bash
pip install mypy
mypy src/
```

## = Resolução de Problemas

### Erro: "Microsoft Visual C++ 14.0 or greater is required"

Se estiver usando Python 3.13 no Windows, algumas dependências podem precisar de compiladores.

**Solução:** Instale as dependências usando pip conforme mostrado na Opção A acima.

### Erro: "Field required" ao importar

Certifique-se de que o arquivo `.env` existe e contém todas as variáveis necessárias:
- `DATABASE_URL`
- `JWT_SECRET_KEY`

### Erro: Module not found

Instale as dependências novamente:

```bash
pip install -r requirements.txt
```

## =Ý Testando a API

### 1. Fazer login (obter token)

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'
```

Resposta:
```json
{
  "access_token": "eyJ..."
}
```

### 2. Criar uma conta

```bash
curl -X POST "http://localhost:8000/accounts/" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "balance": 1000.0}'
```

### 3. Criar uma transação (depósito)

```bash
curl -X POST "http://localhost:8000/transactions/" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"account_id": 1, "type": "deposit", "amount": 500.0}'
```

### 4. Ver extrato da conta

```bash
curl -X GET "http://localhost:8000/accounts/1/transactions?limit=10" \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

## <¯ Próximos Passos

1. Leia o arquivo [BOAS_PRATICAS.md](BOAS_PRATICAS.md) para entender as melhorias implementadas
2. Explore a documentação interativa em http://localhost:8000/docs
3. Execute os testes para garantir que tudo está funcionando
4. Personalize as configurações no arquivo `.env` conforme suas necessidades

## =Þ Suporte

Em caso de problemas:

1. Verifique se todas as dependências foram instaladas
2. Confirme que o arquivo `.env` está configurado corretamente
3. Execute as migrações do banco de dados
4. Consulte o arquivo [BOAS_PRATICAS.md](BOAS_PRATICAS.md) para mais detalhes sobre a arquitetura

---

**Desenvolvido com** FastAPI, SQLAlchemy, Pydantic e boas práticas de engenharia de software.
