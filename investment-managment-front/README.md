# Investment Management Frontend

Frontend do sistema de gerenciamento de investimentos desenvolvido com React + TypeScript + Vite.

## Funcionalidades

- ✅ Autenticação e autorização
- ✅ Cadastro de Investidores
- ✅ Cadastro de Instituições
- ✅ Cadastro e visualização de Projetos
- ✅ Gerenciamento de Investimentos
- ✅ Upload e visualização de Notas Fiscais
- ✅ Dashboards personalizados
- ✅ Relatórios detalhados

## Instalação

1. Instale as dependências:
```bash
npm install
```

2. Inicie o servidor de desenvolvimento:
```bash
npm run dev
```

A aplicação estará disponível em `http://localhost:3000`

## Build para Produção

```bash
npm run build
```

Os arquivos serão gerados na pasta `dist/`

## Estrutura do Projeto

```
src/
├── components/          # Componentes reutilizáveis
│   ├── Layout.tsx
│   └── PrivateRoute.tsx
├── contexts/           # Contextos React
│   └── AuthContext.tsx
├── pages/              # Páginas da aplicação
│   ├── Home.tsx
│   ├── Login.tsx
│   ├── RegisterInvestor.tsx
│   ├── RegisterInstitution.tsx
│   ├── Projects.tsx
│   ├── ProjectDetails.tsx
│   ├── CreateProject.tsx
│   ├── Investments.tsx
│   ├── Invoices.tsx
│   ├── Dashboard.tsx
│   └── Reports.tsx
├── services/           # Serviços e APIs
│   └── api.ts
├── App.tsx            # Componente principal
└── main.tsx           # Entry point
```

## Tecnologias Utilizadas

- React 18
- TypeScript
- Vite
- React Router DOM
- React Query
- Axios
- date-fns

## Configuração da API

A URL da API está configurada em `src/services/api.ts`. Por padrão, aponta para `http://localhost:8000`.

Para alterar, edite o arquivo:

```typescript
const api = axios.create({
  baseURL: 'http://localhost:8000', // Altere aqui
  // ...
})
```





