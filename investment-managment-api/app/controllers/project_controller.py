from typing import List, Optional
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectCreate, ProjectResponse, ProjectUpdate
from app.services.project_service import ProjectService


class ProjectController:
    """Controller para Projetos - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_project(
        project_data: ProjectCreate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectResponse:
        """Cria um novo projeto"""
        return ProjectService.create_project(db, project_data, current_user)

    @staticmethod
    async def list_projects(
        skip: int = 0,
        limit: int = 100,
        institution_id: Optional[int] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[ProjectResponse]:
        """Lista projetos"""
        return ProjectService.list_projects(db, skip=skip, limit=limit, institution_id=institution_id)

    @staticmethod
    async def get_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectResponse:
        """Busca projeto por ID"""
        return ProjectService.get_project_by_id(db, project_id)

    @staticmethod
    async def update_project(
        project_id: int,
        project_update: ProjectUpdate,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> ProjectResponse:
        """Atualiza um projeto"""
        return ProjectService.update_project(db, project_id, project_update, current_user)

    @staticmethod
    async def delete_project(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta um projeto"""
        ProjectService.delete_project(db, project_id, current_user)
        return None

