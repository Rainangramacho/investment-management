from typing import List
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ConsultantCreate, ConsultantResponse
from app.services.consultant_service import ConsultantService


class ConsultantController:
    """Controller para Consultores - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_consultant(
        consultant_data: ConsultantCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ConsultantResponse:
        """Cria um novo consultor"""
        return ConsultantService.create_consultant(db, consultant_data, current_user)

    @staticmethod
    async def list_consultants(
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[ConsultantResponse]:
        """Lista consultores"""
        return ConsultantService.list_consultants(db, current_user, skip=skip, limit=limit)

    @staticmethod
    async def get_consultant(
        consultant_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ConsultantResponse:
        """Busca consultor por ID"""
        return ConsultantService.get_consultant_by_id(db, consultant_id, current_user)

    @staticmethod
    async def get_my_profile(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ConsultantResponse:
        """Busca perfil do consultor logado"""
        if current_user.role.value != "consultant":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only consultants can access this endpoint"
            )
        return ConsultantService.get_consultant_by_user_id(db, current_user.id)

    @staticmethod
    async def delete_consultant(
        consultant_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta consultor"""
        ConsultantService.delete_consultant(db, consultant_id, current_user)
        return None

