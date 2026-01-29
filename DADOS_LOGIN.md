# 📋 Dados de Login - Sistema de Gerenciamento de Investimentos

## Como Popular o Banco com Dados Mockados

### Opção 1: Via Script Python
```bash
cd investment-managment-api
python -m app.seed_data
```

### Opção 2: Via Endpoint da API
Após iniciar o servidor, faça uma requisição POST:
```bash
curl -X POST http://localhost:8000/api/seed/seed
```

Ou acesse a documentação em `http://localhost:8000/docs` e use o endpoint `/api/seed/seed`

---

## 🔐 Dados de Login

### 👤 INVESTIDORES

#### Investidor 1
- **Email:** `investidor1@email.com`
- **Senha:** `senha123`
- **Nome:** João Silva
- **CPF:** 123.456.789-00

#### Investidor 2
- **Email:** `investidor2@email.com`
- **Senha:** `senha123`
- **Nome:** Maria Santos
- **CPF:** 987.654.321-00

---

### 🏢 INSTITUIÇÕES

#### Instituição 1 - ONG Esperança
- **Email:** `instituicao1@email.com`
- **Senha:** `senha123`
- **Nome:** ONG Esperança
- **CNPJ:** 12.345.678/0001-90
- **Descrição:** Organização não governamental focada em educação e desenvolvimento social

**Projetos:**
- Educação para Todos (R$ 50.000,00) - Em Andamento
- Alimentação Saudável (R$ 30.000,00) - Em Andamento

#### Instituição 2 - Fundação Verde
- **Email:** `instituicao2@email.com`
- **Senha:** `senha123`
- **Nome:** Fundação Verde
- **CNPJ:** 98.765.432/0001-10
- **Descrição:** Fundação dedicada à preservação ambiental e sustentabilidade

**Projetos:**
- Reflorestamento Urbano (R$ 75.000,00) - Planejamento
- Energia Solar Comunitária (R$ 100.000,00) - Concluído

---

### 👨‍💼 ADMINISTRADOR

- **Email:** `admin@email.com`
- **Senha:** `admin123`
- **Nome:** Administrador
- **Permissões:** Acesso total ao sistema

---

### 📊 CONSULTOR

#### Consultor 1
- **Email:** `consultor1@email.com`
- **Senha:** `senha123`
- **Nome:** Carlos Consultor
- **Telefone:** (11) 98765-9999
- **Especialidade:** Análise de Investimentos e Relatórios Financeiros
- **Gerenciado por:** Investidor 1 (João Silva)
- **Permissões:** Apenas visualização - acompanha projetos do investidor que o gerencia
- **Observação:** O consultor tem acesso apenas a leitura dos dados dos projetos em que o investidor que o gerencia investiu

**Acesso:**
- Login exclusivo: `/login/consultant`
- Dashboard com projetos do investidor
- Visualização de relatórios
- **Não pode criar ou editar** nenhum dado no sistema

<!-- TODO: NO PERFIL DE CONSULTOR, SÓ DEVEMOS DEIXAR LOGAR PELO ENDPOINT ESPECÍFICO DELE -->
<!-- TODO: fazer upload de nota fiscal -->
<!-- TODO: na tela de investimentos, deve ter uma opção pra adicionar os gastos que estão tendo e os valores devem ser abatidos no valor total do investimento -->

---

## 📊 Dados Mockados Criados

### Projetos
1. **Educação para Todos** (ONG Esperança)
   - Status: Em Andamento
   - Orçamento: R$ 50.000,00
   - Investimentos recebidos: R$ 35.000,00
   - Atividades: 2
   - Pessoas: 2
   - Resultados: 2

2. **Alimentação Saudável** (ONG Esperança)
   - Status: Em Andamento
   - Orçamento: R$ 30.000,00
   - Investimentos recebidos: R$ 10.000,00
   - Atividades: 2
   - Pessoas: 1
   - Resultados: 1

3. **Reflorestamento Urbano** (Fundação Verde)
   - Status: Planejamento
   - Orçamento: R$ 75.000,00
   - Investimentos recebidos: R$ 25.000,00
   - Atividades: 0
   - Pessoas: 1
   - Resultados: 0

4. **Energia Solar Comunitária** (Fundação Verde)
   - Status: Concluído
   - Orçamento: R$ 100.000,00
   - Investimentos recebidos: R$ 30.000,00
   - Atividades: 1
   - Pessoas: 1
   - Resultados: 2

### Investimentos
- Investidor 1 → Educação para Todos: R$ 15.000,00
- Investidor 1 → Alimentação Saudável: R$ 10.000,00
- Investidor 1 → Energia Solar: R$ 30.000,00
- Investidor 2 → Educação para Todos: R$ 20.000,00
- Investidor 2 → Reflorestamento: R$ 25.000,00

### Notas Fiscais
- 5 notas fiscais distribuídas entre os investimentos
- Total em notas fiscais: R$ 36.000,00

---

## 🚀 Como Usar

1. Execute o script de seed para popular o banco
2. Inicie o servidor da API
3. Inicie o frontend
4. Acesse `http://localhost:3000`
5. Faça login com qualquer um dos emails acima
6. Explore o sistema!

---

## ⚠️ Importante

- O script de seed **limpa todos os dados existentes** antes de criar os novos
- Use apenas em ambiente de desenvolvimento
- Não execute em produção sem backup



