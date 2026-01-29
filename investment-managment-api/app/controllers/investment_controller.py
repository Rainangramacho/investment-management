from typing import List, Optional
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Debit, Investment
from app.auth import get_current_user
from app.schemas import InvestmentCreate, InvestmentResponse, InvestmentUpdate, InvestmentListResponse
from app.services.investment_service import InvestmentService


class InvestmentController:
    """Controller para Investimentos - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_investment(
        investment_data: InvestmentCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestmentResponse:
        """Cria um novo investimento"""
        return InvestmentService.create_investment(db, investment_data, current_user)

    @staticmethod
    async def list_investments(
        skip: int = 0,
        limit: int = 100,
        project_id: Optional[int] = None,
        investor_id: Optional[int] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestmentListResponse:
        """Lista investimentos paginados com total de débitos por investimento"""
        investments = InvestmentService.list_investments(
            db,
            skip=skip,
            limit=limit,
            project_id=project_id,
            investor_id=investor_id
        )
        total = Investment.count_all(db, project_id=project_id, investor_id=investor_id)
        total_invested = float(Investment.get_total_invested_sum(db, project_id=project_id, investor_id=investor_id))
        result = []
        for inv in investments:
            total_debits = Debit.get_total_by_investment_id(db, inv.id)
            resp = InvestmentResponse.model_validate(inv)
            resp = resp.model_copy(update={"total_debits": total_debits})
            result.append(resp)
        return InvestmentListResponse(
            investments=result,
            total=total,
            total_invested=total_invested
        )

    @staticmethod
    async def get_investment(
        investment_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestmentResponse:
        """Busca investimento por ID"""
        return InvestmentService.get_investment_by_id(db, investment_id)

    @staticmethod
    async def update_investment(
        investment_id: int,
        investment_update: InvestmentUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InvestmentResponse:
        """Atualiza um investimento"""
        return InvestmentService.update_investment(db, investment_id, investment_update, current_user)

