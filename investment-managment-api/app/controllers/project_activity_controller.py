from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectActivityCreate, ProjectActivityResponse
from app.services.project_activity_service import ProjectActivityService


class ProjectActivityController:
    """Controller para Atividades de Projeto - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_activity(
        activity_data: ProjectActivityCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectActivityResponse:
        """Cria uma nova atividade"""
        return ProjectActivityService.create_activity(db, activity_data, current_user)

    @staticmethod
    async def list_activities_by_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[ProjectActivityResponse]:
        """Lista atividades de um projeto"""
        return ProjectActivityService.list_activities_by_project(db, project_id)

    @staticmethod
    async def get_activity(
        activity_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectActivityResponse:
        """Busca atividade por ID"""
        return ProjectActivityService.get_activity_by_id(db, activity_id)

    @staticmethod
    async def delete_activity(
        activity_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta uma atividade"""
        ProjectActivityService.delete_activity(db, activity_id, current_user)
        return None

