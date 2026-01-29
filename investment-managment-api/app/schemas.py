from __future__ import annotations
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from app.models import UserRole, ProjectStatus, InvestmentStatus


# Schemas de Usuário
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Schemas de Investidor
class InvestorBase(BaseModel):
    cpf_cnpj: str
    phone: Optional[str] = None
    address: Optional[str] = None


class InvestorCreate(InvestorBase):
    user: UserCreate


class InvestorResponse(InvestorBase):
    id: int
    user_id: int
    created_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True


# Schemas de Instituição
class InstitutionBase(BaseModel):
    cnpj: str
    phone: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None


class InstitutionCreate(InstitutionBase):
    user: UserCreate


class InstitutionResponse(InstitutionBase):
    id: int
    user_id: int
    created_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True


# Schemas de Consultor
class ConsultantBase(BaseModel):
    investor_id: int
    phone: Optional[str] = None
    specialty: Optional[str] = None


class ConsultantCreate(ConsultantBase):
    user: UserCreate


class ConsultantResponse(ConsultantBase):
    id: int
    user_id: int
    created_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True


# Schemas de Projeto
class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    budget: float
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class ProjectCreate(ProjectBase):
    institution_id: int


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[ProjectStatus] = None
    budget: Optional[float] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ProjectResponse(ProjectBase):
    id: int
    institution_id: int
    status: ProjectStatus
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Schemas de Investimento
class InvestmentBase(BaseModel):
    amount: float
    notes: Optional[str] = None


class InvestmentCreate(InvestmentBase):
    project_id: int


class InvestmentUpdate(BaseModel):
    amount: Optional[float] = None
    status: Optional[InvestmentStatus] = None
    notes: Optional[str] = None


class InvestmentResponse(InvestmentBase):
    id: int
    investor_id: int
    project_id: int
    project: ProjectResponse  # Incluir o objeto project completo
    status: InvestmentStatus
    investment_date: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None
    total_debits: Optional[float] = None  # Total de débitos (gasto) do investimento

    class Config:
        from_attributes = True


class InvestmentListResponse(BaseModel):
    """Resposta paginada da listagem de investimentos"""
    investments: List[InvestmentResponse]
    total: int  # Total de registros (para paginação)
    total_invested: float  # Soma total investido (todos os investimentos)


# Schemas de Débito
class DebitBase(BaseModel):
    amount: float
    description: str


class DebitCreate(DebitBase):
    investment_id: int


class DebitUpdate(BaseModel):
    amount: Optional[float] = None
    description: Optional[str] = None


class DebitResponse(DebitBase):
    id: int
    investment_id: int
    investment: InvestmentResponse  # Incluir o objeto investment completo com project
    invoice_file_path: Optional[str] = None
    debit_date: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class DebitListResponse(BaseModel):
    debits: List[DebitResponse]
    total: int  # Total de registros para paginação
    total_amount: float  # Soma total dos valores de todos os débitos


# Schemas de Atividade do Projeto
class ProjectActivityBase(BaseModel):
    title: str
    description: Optional[str] = None


class ProjectActivityCreate(ProjectActivityBase):
    project_id: int


class ProjectActivityResponse(ProjectActivityBase):
    id: int
    project_id: int
    activity_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True


# Schemas de Pessoa do Projeto
class ProjectPersonBase(BaseModel):
    name: str
    role: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None


class ProjectPersonCreate(ProjectPersonBase):
    project_id: int


class ProjectPersonResponse(ProjectPersonBase):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Schemas de Resultado do Projeto
class ProjectResultBase(BaseModel):
    title: str
    description: Optional[str] = None
    metric_value: Optional[float] = None
    metric_unit: Optional[str] = None


class ProjectResultCreate(ProjectResultBase):
    project_id: int


class ProjectResultResponse(ProjectResultBase):
    id: int
    project_id: int
    result_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True


# Schemas de Dashboard
class DashboardProjectSummary(BaseModel):
    project: ProjectResponse
    total_invested: float
    total_debits: float
    net_invested: float  # total_invested - total_debits
    activities_count: int
    people_count: int
    results_count: int

    class Config:
        from_attributes = True


# Schemas de Autenticação
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None



