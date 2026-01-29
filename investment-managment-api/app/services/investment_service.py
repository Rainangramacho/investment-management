from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from app.models import Investment, Investor, Project
from app.models import InvestmentStatus, UserRole


class InvestmentService:
    """Service com a lógica de negócio para Investimentos"""

    @staticmethod
    def create_investment(
        db: Session,
        investment_data,
        current_user
    ) -> Investment:
        """
        Cria um novo investimento
        Lógica de negócio: validações e criação
        """
        # Validações
        if investment_data.amount <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Investment amount must be greater than zero"
            )
        
        # Verificar se o projeto existe
        project = Project.get_by_id(db, investment_data.project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        # Buscar investidor associado ao usuário
        investor = Investor.get_by_user_id(db, current_user.id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor profile not found"
            )
        
        try:
            db_investment = Investment(
                investor_id=investor.id,
                project_id=investment_data.project_id,
                amount=investment_data.amount,
                notes=investment_data.notes
            )
            db.add(db_investment)
            db.commit()
            db.refresh(db_investment)
            # Carregar o projeto para incluir na resposta
            db_investment = Investment.get_by_id(db, db_investment.id, load_project=True)
            return db_investment
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating investment: {str(e)}"
            )

    @staticmethod
    def get_investment_by_id(db: Session, investment_id: int) -> Investment:
        """Busca investimento por ID"""
        investment = Investment.get_by_id(db, investment_id, load_project=True)
        if not investment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investment not found"
            )
        return investment

    @staticmethod
    def list_investments(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        project_id: Optional[int] = None,
        investor_id: Optional[int] = None
    ) -> List[Investment]:
        """Lista investimentos com filtros opcionais"""
        return Investment.get_all(
            db,
            skip=skip,
            limit=limit,
            project_id=project_id,
            investor_id=investor_id,
            load_project=True
        )

    @staticmethod
    def update_investment(
        db: Session,
        investment_id: int,
        investment_update,
        current_user
    ) -> Investment:
        """Atualiza um investimento"""
        investment = Investment.get_by_id(db, investment_id)
        if not investment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investment not found"
            )
        
        # Verificar se o usuário tem permissão (deve ser o investidor dono ou admin)
        investor = Investor.get_by_user_id(db, current_user.id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor profile not found"
            )
        
        # Verificar permissões: admin ou o próprio investidor
        if current_user.role != UserRole.ADMIN and investment.investor_id != investor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions to update this investment"
            )
        
        # Validações
        update_data = investment_update.dict(exclude_unset=True)
        
        if "amount" in update_data and update_data["amount"] <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Investment amount must be greater than zero"
            )
        
        # Atualizar campos
        for field, value in update_data.items():
            setattr(investment, field, value)
        
        db.commit()
        db.refresh(investment)
        # Carregar relacionamentos
        investment = Investment.get_by_id(db, investment.id, load_project=True)
        return investment

