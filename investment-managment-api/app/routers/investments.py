from typing import Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import InvestmentCreate, InvestmentResponse, InvestmentUpdate, InvestmentListResponse
from app.controllers.investment_controller import InvestmentController

router = APIRouter()


@router.post("/", response_model=InvestmentResponse, status_code=201)
async def create_investment(
    investment: InvestmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria um novo investimento"""
    return await InvestmentController.create_investment(investment, db, current_user)


@router.get("/", response_model=InvestmentListResponse)
async def list_investments(
    skip: int = 0,
    limit: int = 100,
    project_id: Optional[int] = None,
    investor_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista investimentos (paginado)"""
    return await InvestmentController.list_investments(skip, limit, project_id, investor_id, db, current_user)


@router.get("/{investment_id}", response_model=InvestmentResponse)
async def get_investment(
    investment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca investimento por ID"""
    return await InvestmentController.get_investment(investment_id, db, current_user)


@router.patch("/{investment_id}", response_model=InvestmentResponse)
async def update_investment(
    investment_id: int,
    investment_update: InvestmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Atualiza um investimento (incluindo status)"""
    return await InvestmentController.update_investment(investment_id, investment_update, db, current_user)



