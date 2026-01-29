from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import InvestorCreate, InvestorResponse
from app.controllers.investor_controller import InvestorController

router = APIRouter()


@router.post("/", response_model=InvestorResponse, status_code=201)
async def create_investor(
    investor: InvestorCreate,
    db: Session = Depends(get_db)
):
    """Cria um novo investidor"""
    return await InvestorController.create_investor(investor, db)


@router.get("/", response_model=List[InvestorResponse])
async def list_investors(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista todos os investidores"""
    return await InvestorController.list_investors(skip, limit, db, current_user)


@router.get("/{investor_id}", response_model=InvestorResponse)
async def get_investor(
    investor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca investidor por ID"""
    return await InvestorController.get_investor(investor_id, db, current_user)


@router.get("/me/investments", response_model=InvestorResponse)
async def get_my_investments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca investimentos do usuário logado"""
    return await InvestorController.get_my_investments(db, current_user)



