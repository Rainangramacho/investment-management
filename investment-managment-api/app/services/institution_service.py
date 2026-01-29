from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import Institution, User
from app.schemas import InstitutionCreate, InstitutionResponse
from app.auth import get_password_hash


class InstitutionService:
    """Service com a lógica de negócio para Instituições"""

    @staticmethod
    def create_institution(db: Session, institution_data: InstitutionCreate) -> Institution:
        """
        Cria uma nova instituição
        Lógica de negócio: validações e criação
        """
        # Verificar se email já existe
        existing_user = User.get_by_email(db, institution_data.user.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Verificar se CNPJ já existe
        existing_institution = Institution.get_by_cnpj(db, institution_data.cnpj)
        if existing_institution:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="CNPJ already registered"
            )
        
        try:
            # Criar usuário
            db_user = User(
                email=institution_data.user.email,
                hashed_password=get_password_hash(institution_data.user.password),
                full_name=institution_data.user.full_name,
                role=institution_data.user.role
            )
            db.add(db_user)
            db.flush()
            
            # Criar instituição
            db_institution = Institution(
                user_id=db_user.id,
                cnpj=institution_data.cnpj,
                phone=institution_data.phone,
                address=institution_data.address,
                description=institution_data.description
            )
            db.add(db_institution)
            db.commit()
            db.refresh(db_institution)
            
            return db_institution
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating institution: {str(e)}"
            )

    @staticmethod
    def get_institution_by_id(db: Session, institution_id: int) -> Institution:
        """Busca instituição por ID"""
        institution = Institution.get_by_id(db, institution_id)
        if not institution:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Institution not found"
            )
        return institution

    @staticmethod
    def get_institution_by_user_id(db: Session, user_id: int) -> Institution:
        """Busca instituição por user_id"""
        institution = Institution.get_by_user_id(db, user_id)
        if not institution:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Institution profile not found"
            )
        return institution

    @staticmethod
    def list_institutions(db: Session, skip: int = 0, limit: int = 100) -> List[Institution]:
        """Lista todas as instituições com paginação"""
        return Institution.get_all(db, skip=skip, limit=limit)

