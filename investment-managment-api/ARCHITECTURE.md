# Arquitetura do Projeto - MVC com Services

## Estrutura

O projeto segue a arquitetura MVC (Model-View-Controller) adaptada, onde:

- **Controllers**: Recebem requests HTTP e chamam Services
- **Services**: Contêm a lógica de negócio principal
- **Models**: Contêm as queries do banco de dados (métodos de classe)

**Fluxo:** `Router → Controller → Service → Model → Database`

## Estrutura de Pastas

```
app/
├── controllers/          # Controllers que recebem requests HTTP
│   ├── __init__.py
│   ├── investor_controller.py
│   ├── institution_controller.py
│   └── ...
├── services/            # Services com lógica de negócio
│   ├── __init__.py
│   ├── investor_service.py
│   ├── institution_service.py
│   └── ...
├── models.py            # Models com queries do banco (métodos de classe)
├── routers/             # Routers que chamam Controllers
│   ├── investors.py
│   ├── institutions.py
│   └── ...
└── schemas.py           # Schemas Pydantic para validação
```

## Padrão de Implementação

### 1. Model (Queries)
```python
class Investor(Base):
    # ... campos ...
    
    @classmethod
    def get_by_id(cls, db, investor_id: int):
        """Busca investidor por ID"""
        return db.query(cls).filter(cls.id == investor_id).first()
    
    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100):
        """Lista todos os investidores"""
        return db.query(cls).offset(skip).limit(limit).all()
```

### 2. Service (Lógica de Negócio)
```python
class InvestorService:
    @staticmethod
    def create_investor(db: Session, investor_data: InvestorCreate) -> Investor:
        # Validações
        # Lógica de negócio
        # Chama Model para queries
        investor = Investor.get_by_id(db, investor_id)
        return investor
```

### 3. Controller (HTTP Layer)
```python
class InvestorController:
    @staticmethod
    async def create_investor(
        investor_data: InvestorCreate,
        db: Session = Depends(get_db)
    ) -> InvestorResponse:
        return InvestorService.create_investor(db, investor_data)
```

### 4. Router (Endpoints)
```python
@router.post("/", response_model=InvestorResponse)
async def create_investor(
    investor: InvestorCreate,
    db: Session = Depends(get_db)
):
    return await InvestorController.create_investor(investor, db)
```

## Regras

1. **Models**: Apenas queries do banco de dados (métodos de classe `@classmethod`)
2. **Services**: Toda a lógica de negócio, validações e regras
3. **Controllers**: Apenas recebem requests e chamam Services
4. **Routers**: Apenas definem endpoints e chamam Controllers

## Benefícios

- **Separação de responsabilidades**: Cada camada tem uma função clara
- **Testabilidade**: Services podem ser testados independentemente
- **Manutenibilidade**: Código organizado e fácil de encontrar
- **Reutilização**: Services podem ser chamados por diferentes Controllers

