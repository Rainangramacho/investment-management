from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectPersonCreate, ProjectPersonResponse
from app.services.project_person_service import ProjectPersonService


class ProjectPersonController:
    """Controller para Pessoas de Projeto - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_person(
        person_data: ProjectPersonCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectPersonResponse:
        """Cria uma nova pessoa"""
        return ProjectPersonService.create_person(db, person_data, current_user)

    @staticmethod
    async def list_people_by_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[ProjectPersonResponse]:
        """Lista pessoas de um projeto"""
        return ProjectPersonService.list_people_by_project(db, project_id)

    @staticmethod
    async def get_person(
        person_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectPersonResponse:
        """Busca pessoa por ID"""
        return ProjectPersonService.get_person_by_id(db, person_id)

    @staticmethod
    async def delete_person(
        person_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta uma pessoa"""
        ProjectPersonService.delete_person(db, person_id, current_user)
        return None

