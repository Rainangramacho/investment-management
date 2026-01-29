# Investment Management API

API backend para gerenciamento de investimentos desenvolvida com FastAPI.

## Funcionalidades

- ✅ Autenticação e autorização
- ✅ Cadastro de Investidores
- ✅ Cadastro de Instituições
- ✅ Cadastro de Projetos
- ✅ Gerenciamento de Investimentos
- ✅ Upload e gerenciamento de Notas Fiscais
- ✅ Atividades dos Projetos
- ✅ Pessoas envolvidas nos Projetos
- ✅ Resultados dos Projetos
- ✅ Dashboards
- ✅ Relatórios

## Instalação

1. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite o arquivo .env com suas configurações
```

4. Execute as migrações (se usar Alembic):
```bash
alembic upgrade head
```

5. Popule o banco com dados mockados (OPCIONAL):
```bash
# Opção 1: Via script Python
python -m app.seed_data

# Opção 2: Via endpoint da API (após iniciar o servidor)
curl -X POST http://localhost:8000/api/seed/seed
```

6. Inicie o servidor:
```bash
uvicorn app.main:app --reload
# ou
python run.py
```

A API estará disponível em `http://localhost:8000`

## Dados Mockados

Após executar o script de seed, você terá os seguintes dados de login:

### 👤 Investidores:
- **Email:** `investidor1@email.com` | **Senha:** `senha123`
- **Email:** `investidor2@email.com` | **Senha:** `senha123`

### 🏢 Instituições:
- **Email:** `instituicao1@email.com` | **Senha:** `senha123`
- **Email:** `instituicao2@email.com` | **Senha:** `senha123`

### 👨‍💼 Administrador:
- **Email:** `admin@email.com` | **Senha:** `admin123`

### 📊 Dados Criados:
- 2 Investidores
- 2 Instituições
- 4 Projetos (diferentes status)
- 5 Investimentos
- 5 Notas Fiscais
- 5 Atividades de Projetos
- 5 Pessoas Envolvidas
- 5 Resultados de Projetos

## Documentação

A documentação interativa da API está disponível em:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Estrutura do Projeto

```
app/
├── __init__.py
├── main.py              # Aplicação principal
├── database.py          # Configuração do banco de dados
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Schemas Pydantic
├── auth.py              # Autenticação e segurança
└── routers/             # Endpoints da API
    ├── auth.py
    ├── investors.py
    ├── institutions.py
    ├── projects.py
    ├── investments.py
    ├── invoices.py
    ├── project_activities.py
    ├── project_people.py
    ├── project_results.py
    ├── dashboards.py
    └── reports.py
```

## Endpoints Principais

### Autenticação
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Usuário atual

### Investidores
- `POST /api/investors` - Criar investidor
- `GET /api/investors` - Listar investidores
- `GET /api/investors/{id}` - Obter investidor

### Instituições
- `POST /api/institutions` - Criar instituição
- `GET /api/institutions` - Listar instituições
- `GET /api/institutions/{id}` - Obter instituição

### Projetos
- `POST /api/projects` - Criar projeto
- `GET /api/projects` - Listar projetos
- `GET /api/projects/{id}` - Obter projeto
- `PATCH /api/projects/{id}` - Atualizar projeto
- `DELETE /api/projects/{id}` - Deletar projeto

### Investimentos
- `POST /api/investments` - Criar investimento
- `GET /api/investments` - Listar investimentos
- `GET /api/investments/{id}` - Obter investimento

### Notas Fiscais
- `POST /api/invoices` - Upload de nota fiscal
- `GET /api/invoices` - Listar notas fiscais
- `GET /api/invoices/{id}` - Obter nota fiscal

### Dashboards
- `GET /api/dashboards/projects/{id}` - Dashboard do projeto
- `GET /api/dashboards/investor/my-projects` - Projetos do investidor
- `GET /api/dashboards/institution/my-projects` - Projetos da instituição

### Relatórios
- `GET /api/reports/project/{id}/full` - Relatório completo do projeto
- `GET /api/reports/investor/summary` - Resumo do investidor
- `GET /api/reports/institution/summary` - Resumo da instituição

