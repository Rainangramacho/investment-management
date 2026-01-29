# Permissões e Funcionalidades por Perfil

## 📊 Resumo de Permissões

### 🟢 ADMIN
- ✅ **Pode fazer TUDO** (acesso total ao sistema)
- ✅ Criar, editar, deletar investimentos
- ✅ Cadastrar débitos em qualquer investimento
- ✅ Editar e deletar qualquer débito
- ✅ Acessar todos os dashboards e relatórios

### 💰 INVESTOR (Investidor)
- ✅ **Criar investimentos** (próprios)
- ✅ **Editar seus próprios investimentos** (amount, status, notes)
- ✅ **Cadastrar débitos** apenas nos seus próprios investimentos
- ✅ **Editar e deletar débitos** apenas dos seus próprios investimentos
- ✅ Visualizar seus próprios investimentos e débitos
- ❌ **NÃO pode** editar/cadastrar débitos em investimentos de outros investidores

### 🏢 INSTITUTION (Instituição)
- ❌ **NÃO pode** criar, editar ou deletar investimentos
- ❌ **NÃO pode** cadastrar, editar ou deletar débitos
- ✅ Visualizar investimentos recebidos nos seus projetos
- ✅ Gerenciar seus projetos

### 📊 CONSULTANT (Consultor)
- ❌ **NÃO pode** criar, editar ou deletar investimentos
- ❌ **NÃO pode** cadastrar, editar ou deletar débitos
- ✅ Visualizar investimentos e débitos dos investimentos do investidor que o gerencia
- ✅ Apenas visualização (read-only)

---

## 🔍 Detalhamento por Funcionalidade

### Editar Investimento (`PATCH /api/investments/{investment_id}`)
**Permissões:**
- ✅ **ADMIN**: Pode editar qualquer investimento
- ✅ **INVESTOR**: Pode editar apenas seus próprios investimentos
- ❌ **INSTITUTION**: Não pode editar
- ❌ **CONSULTANT**: Não pode editar

**Campos editáveis:**
- `amount` (valor)
- `status` (pending, approved, rejected, completed)
- `notes` (observações)

### Cadastrar Débito (`POST /api/debits/`)
**Permissões:**
- ✅ **ADMIN**: Pode cadastrar débito em qualquer investimento
- ✅ **INVESTOR**: Pode cadastrar débito apenas nos seus próprios investimentos
- ❌ **INSTITUTION**: Não pode cadastrar
- ❌ **CONSULTANT**: Não pode cadastrar

**Validações:**
- Investimento deve existir
- Investidor só pode criar débitos em investimentos que ele próprio criou
- Admin pode criar em qualquer investimento

### Editar/Deletar Débito
**Permissões:**
- ✅ **ADMIN**: Pode editar/deletar qualquer débito
- ✅ **INVESTOR**: Pode editar/deletar apenas débitos dos seus próprios investimentos
- ❌ **INSTITUTION**: Não pode editar/deletar
- ❌ **CONSULTANT**: Não pode editar/deletar

### Visualizar Investimentos e Débitos
**Permissões:**
- ✅ **ADMIN**: Vê todos
- ✅ **INVESTOR**: Vê apenas os seus próprios
- ✅ **INSTITUTION**: Vê investimentos recebidos nos seus projetos
- ✅ **CONSULTANT**: Vê investimentos do investidor que o gerencia (read-only)

---

## 🔐 Segurança

Todas as validações de permissão são feitas no **Service Layer**, garantindo que:
1. Apenas usuários autorizados possam modificar dados
2. Investidores só possam modificar seus próprios investimentos
3. Consultores tenham acesso apenas de leitura
4. Admin tenha acesso total ao sistema

