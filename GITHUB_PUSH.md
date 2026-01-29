# Enviar o projeto para o GitHub

Repositório: **https://github.com/Rainangramacho/investment-management**

## Comandos (execute no terminal)

```bash
cd "/home/rainan/Downloads/Projetos pessoais/investment-managment-project"

# Adicionar o remote (só na primeira vez)
git remote add origin https://github.com/Rainangramacho/investment-management.git

# Enviar o branch main
git push -u origin main
```

Se aparecer que `origin` já existe, use:

```bash
git remote set-url origin https://github.com/Rainangramacho/investment-management.git
git push -u origin main
```

Se o GitHub pedir autenticação, use seu usuário do GitHub e um **Personal Access Token** (não a senha da conta).
