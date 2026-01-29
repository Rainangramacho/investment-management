from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import Investor, User
from app.schemas import InvestorCreate, InvestorResponse
from app.auth import get_password_hash


class InvestorService:
    """Service com a lógica de negócio para Investidores"""

    @staticmethod
    def create_investor(db: Session, investor_data: InvestorCreate) -> Investor:
        """
        Cria um novo investidor
        Lógica de negócio: validações e criação
        """
        # Verificar se email já existe
        existing_user = User.get_by_email(db, investor_data.user.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Verificar se CPF/CNPJ já existe
        existing_investor = Investor.get_by_cpf_cnpj(db, investor_data.cpf_cnpj)
        if existing_investor:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="CPF/CNPJ already registered"
            )
        
        try:
            # Criar usuário
            db_user = User(
                email=investor_data.user.email,
                hashed_password=get_password_hash(investor_data.user.password),
                full_name=investor_data.user.full_name,
                role=investor_data.user.role
            )
            db.add(db_user)
            db.flush()
            
            # Criar investidor
            db_investor = Investor(
                user_id=db_user.id,
                cpf_cnpj=investor_data.cpf_cnpj,
                phone=investor_data.phone,
                address=investor_data.address
            )
            db.add(db_investor)
            db.commit()
            db.refresh(db_investor)
            
            return db_investor
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating investor: {str(e)}"
            )

    @staticmethod
    def get_investor_by_id(db: Session, investor_id: int) -> Investor:
        """Busca investidor por ID"""
        investor = Investor.get_by_id(db, investor_id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor not found"
            )
        return investor

    @staticmethod
    def get_investor_by_user_id(db: Session, user_id: int) -> Investor:
        """Busca investidor por user_id"""
        investor = Investor.get_by_user_id(db, user_id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor profile not found"
            )
        return investor

    @staticmethod
    def list_investors(db: Session, skip: int = 0, limit: int = 100) -> List[Investor]:
        """Lista todos os investidores com paginação"""
        return Investor.get_all(db, skip=skip, limit=limit)

