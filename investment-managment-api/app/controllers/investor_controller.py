from typing import List
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import InvestorCreate, InvestorResponse
from app.services.investor_service import InvestorService


class InvestorController:
    """Controller para Investidores - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_investor(
        investor_data: InvestorCreate,
        db: Session = Depends(get_db)
    ) -> InvestorResponse:
        """Cria um novo investidor"""
        investor = InvestorService.create_investor(db, investor_data)
        return investor

    @staticmethod
    async def list_investors(
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[InvestorResponse]:
        """Lista todos os investidores"""
        return InvestorService.list_investors(db, skip=skip, limit=limit)

    @staticmethod
    async def get_investor(
        investor_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestorResponse:
        """Busca investidor por ID"""
        return InvestorService.get_investor_by_id(db, investor_id)

    @staticmethod
    async def get_my_investments(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestorResponse:
        """Busca investimentos do usuário logado"""
        return InvestorService.get_investor_by_user_id(db, current_user.id)

