from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import Consultant, User, Investor, UserRole
from app.schemas import ConsultantCreate, ConsultantResponse
from app.auth import get_password_hash


class ConsultantService:
    """Service com a lógica de negócio para Consultores"""

    @staticmethod
    def create_consultant(
        db: Session,
        consultant_data: ConsultantCreate,
        current_user: User
    ) -> Consultant:
        """
        Cria um novo consultor
        Lógica de negócio: validações e criação
        """
        # Verificar se o usuário atual é um investidor
        investor = Investor.get_by_user_id(db, current_user.id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only investors can create consultants"
            )
        
        # Verificar se o investor_id fornecido corresponde ao investidor atual (ou admin pode criar para qualquer investidor)
        if current_user.role != UserRole.ADMIN and consultant_data.investor_id != investor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only create consultants for your own investor profile"
            )
        
        # Verificar se o investor_id existe
        target_investor = Investor.get_by_id(db, consultant_data.investor_id)
        if not target_investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor not found"
            )
        
        # Verificar se email já existe
        existing_user = User.get_by_email(db, consultant_data.user.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        try:
            # Criar usuário
            db_user = User(
                email=consultant_data.user.email,
                hashed_password=get_password_hash(consultant_data.user.password),
                full_name=consultant_data.user.full_name,
                role=UserRole.CONSULTANT  # Sempre será consultant
            )
            db.add(db_user)
            db.flush()
            
            # Criar consultor
            db_consultant = Consultant(
                user_id=db_user.id,
                investor_id=consultant_data.investor_id,
                phone=consultant_data.phone,
                specialty=consultant_data.specialty
            )
            db.add(db_consultant)
            db.commit()
            db.refresh(db_consultant)
            
            return db_consultant
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating consultant: {str(e)}"
            )

    @staticmethod
    def list_consultants(
        db: Session,
        current_user: User,
        skip: int = 0,
        limit: int = 100
    ) -> List[Consultant]:
        """Lista consultores - investidores veem apenas seus consultores, admin vê todos"""
        if current_user.role == UserRole.ADMIN:
            return Consultant.get_all(db, skip=skip, limit=limit)
        else:
            # Buscar investidor associado ao usuário
            investor = Investor.get_by_user_id(db, current_user.id)
            if not investor:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only investors and admins can list consultants"
                )
            return Consultant.get_by_investor_id(db, investor.id, skip=skip, limit=limit)

    @staticmethod
    def get_consultant_by_id(
        db: Session,
        consultant_id: int,
        current_user: User
    ) -> Consultant:
        """Busca consultor por ID com verificação de permissões"""
        consultant = Consultant.get_by_id(db, consultant_id)
        if not consultant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Consultant not found"
            )
        
        # Verificar permissões: admin, o próprio consultor, ou o investidor que o gerencia
        if current_user.role == UserRole.ADMIN:
            return consultant
        
        if consultant.user_id == current_user.id:
            return consultant
        
        investor = Investor.get_by_user_id(db, current_user.id)
        if investor and consultant.investor_id == investor.id:
            return consultant
        
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )

    @staticmethod
    def get_consultant_by_user_id(db: Session, user_id: int) -> Consultant:
        """Busca consultor por user_id"""
        consultant = Consultant.get_by_user_id(db, user_id)
        if not consultant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Consultant profile not found"
            )
        return consultant

    @staticmethod
    def delete_consultant(
        db: Session,
        consultant_id: int,
        current_user: User
    ):
        """Deleta consultor - apenas investidor que o gerencia ou admin"""
        consultant = Consultant.get_by_id(db, consultant_id)
        if not consultant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Consultant not found"
            )
        
        # Verificar permissões
        if current_user.role == UserRole.ADMIN:
            db.delete(consultant)
            db.delete(consultant.user)
            db.commit()
            return
        
        investor = Investor.get_by_user_id(db, current_user.id)
        if investor and consultant.investor_id == investor.id:
            db.delete(consultant)
            db.delete(consultant.user)
            db.commit()
            return
        
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )

