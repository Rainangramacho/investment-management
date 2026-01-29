from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import ProjectActivity, Project, Institution
from app.schemas import ProjectActivityCreate


class ProjectActivityService:
    """Service com a lógica de negócio para Atividades de Projeto"""

    @staticmethod
    def create_activity(
        db: Session,
        activity_data: ProjectActivityCreate,
        current_user
    ) -> ProjectActivity:
        """Cria uma nova atividade de projeto"""
        # Verificar se o projeto existe
        project = Project.get_by_id(db, activity_data.project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        # Verificar permissões
        institution = Institution.get_by_id(db, project.institution_id)
        if current_user.role.value != "admin" and institution.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        
        db_activity = ProjectActivity(**activity_data.dict())
        db.add(db_activity)
        db.commit()
        db.refresh(db_activity)
        return db_activity

    @staticmethod
    def get_activity_by_id(db: Session, activity_id: int) -> ProjectActivity:
        """Busca atividade por ID"""
        activity = ProjectActivity.get_by_id(db, activity_id)
        if not activity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Activity not found"
            )
        return activity

    @staticmethod
    def list_activities_by_project(db: Session, project_id: int) -> List[ProjectActivity]:
        """Lista atividades de um projeto"""
        return ProjectActivity.get_by_project_id(db, project_id)

    @staticmethod
    def delete_activity(
        db: Session,
        activity_id: int,
        current_user
    ):
        """Deleta uma atividade"""
        activity = ProjectActivity.get_by_id(db, activity_id)
        if not activity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Activity not found"
            )
        
        # Verificar permissões
        project = Project.get_by_id(db, activity.project_id)
        institution = Institution.get_by_id(db, project.institution_id)
        if current_user.role.value != "admin" and institution.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        
        db.delete(activity)
        db.commit()

