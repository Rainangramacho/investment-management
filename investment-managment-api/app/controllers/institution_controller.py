from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import InstitutionCreate, InstitutionResponse
from app.services.institution_service import InstitutionService


class InstitutionController:
    """Controller para Instituições - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_institution(
        institution_data: InstitutionCreate,
        db: Session = Depends(get_db)
    ) -> InstitutionResponse:
        """Cria uma nova instituição"""
        institution = InstitutionService.create_institution(db, institution_data)
        return institution

    @staticmethod
    async def list_institutions(
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[InstitutionResponse]:
        """Lista todas as instituições"""
        return InstitutionService.list_institutions(db, skip=skip, limit=limit)

    @staticmethod
    async def get_institution(
        institution_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> InstitutionResponse:
        """Busca instituição por ID"""
        return InstitutionService.get_institution_by_id(db, institution_id)

