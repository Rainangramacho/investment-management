# Sistema de Gerenciamento de Investimentos

Sistema completo para gerenciamento de investimentos onde organizações recebem investimentos de investidores, e os investidores podem acompanhar o andamento dos investimentos, saber como o dinheiro está sendo aplicado nos projetos e muito mais.

## Estrutura do Projeto

O projeto é dividido em duas partes principais:

1. **Backend (API)** - `investment-managment-api/`
   - Desenvolvido com Python e FastAPI
   - Responsável por toda a lógica de negócio e banco de dados

2. **Frontend** - `investment-managment-front/`
   - Desenvolvido com React + TypeScript + Vite
   - Interface web para interação com o sistema

## Funcionalidades

### 1. Site
- Página inicial com visão geral do sistema
- Navegação intuitiva entre as seções

### 2. Cadastro de Investidor
- Registro de investidores com dados pessoais
- Autenticação e controle de acesso

### 3. Cadastro de Instituição
- Registro de instituições que recebem investimentos
- Gestão de projetos e investimentos recebidos

### 4. Cadastro de Projetos
- Criação e gerenciamento de projetos
- Definição de orçamento, prazos e status

### 5. Envio de Nota Fiscal
- Upload de notas fiscais relacionadas aos investimentos
- Acompanhamento de gastos e comprovações

### 6. Dashboards
- **Para Investidores:**
  - Visualização de projetos apoiados
  - Acompanhamento de investimentos realizados
  - Métricas de notas fiscais

- **Para Instituições:**
  - Visão geral dos projetos
  - Total recebido em investimentos
  - Estatísticas de atividades, pessoas e resultados

### 7. Relatórios
- Relatórios detalhados por investidor
- Relatórios detalhados por instituição
- Filtros por período
- Exportação para impressão

## Tecnologias Utilizadas

### Backend
- Python 3.10+
- FastAPI
- SQLAlchemy
- PostgreSQL (ou SQLite para desenvolvimento)
- JWT para autenticação
- Pydantic para validação

### Frontend
- React 18
- TypeScript
- Vite
- React Router DOM
- React Query
- Axios
- date-fns

## Instalação e Configuração

### Backend

1. Entre no diretório da API:
```bash
cd investment-managment-api
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite o arquivo .env com suas configurações
```

5. Inicie o servidor:
```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`
Documentação: `http://localhost:8000/docs`

### Frontend

1. Entre no diretório do frontend:
```bash
cd investment-managment-front
```

2. Instale as dependências:
```bash
npm install
```

3. Inicie o servidor de desenvolvimento:
```bash
npm run dev
```

A aplicação estará disponível em `http://localhost:3000`

## Estrutura de Dados

### Principais Entidades

- **User**: Usuários do sistema (investidores, instituições, admin)
- **Investor**: Perfil de investidor
- **Institution**: Perfil de instituição
- **Project**: Projetos que recebem investimentos
- **Investment**: Investimentos realizados
- **Invoice**: Notas fiscais dos investimentos
- **ProjectActivity**: Atividades desenvolvidas no projeto
- **ProjectPerson**: Pessoas envolvidas no projeto
- **ProjectResult**: Resultados alcançados pelo projeto

## Fluxo de Uso

1. **Cadastro**: Investidores e instituições se cadastram no sistema
2. **Login**: Autenticação com email e senha
3. **Criação de Projetos**: Instituições criam projetos que precisam de investimento
4. **Investimento**: Investidores realizam investimentos em projetos
5. **Acompanhamento**: 
   - Instituições registram atividades, pessoas e resultados
   - Instituições fazem upload de notas fiscais
   - Investidores acompanham o progresso através de dashboards
6. **Relatórios**: Geração de relatórios detalhados

## Próximos Passos

- [ ] Implementar testes automatizados
- [ ] Adicionar notificações por email
- [ ] Implementar gráficos nos dashboards
- [ ] Adicionar exportação de relatórios em PDF
- [ ] Implementar sistema de aprovação de investimentos
- [ ] Adicionar comentários e feedback nos projetos
- [ ] Implementar busca e filtros avançados

## Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## Licença

Este projeto está sob a licença MIT.





