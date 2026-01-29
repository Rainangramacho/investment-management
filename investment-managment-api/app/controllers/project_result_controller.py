from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectResultCreate, ProjectResultResponse
from app.services.project_result_service import ProjectResultService


class ProjectResultController:
    """Controller para Resultados de Projeto - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_result(
        result_data: ProjectResultCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectResultResponse:
        """Cria um novo resultado"""
        return ProjectResultService.create_result(db, result_data, current_user)

    @staticmethod
    async def list_results_by_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[ProjectResultResponse]:
        """Lista resultados de um projeto"""
        return ProjectResultService.list_results_by_project(db, project_id)

    @staticmethod
    async def get_result(
        result_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectResultResponse:
        """Busca resultado por ID"""
        return ProjectResultService.get_result_by_id(db, result_id)

    @staticmethod
    async def delete_result(
        result_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta um resultado"""
        ProjectResultService.delete_result(db, result_id, current_user)
        return None

