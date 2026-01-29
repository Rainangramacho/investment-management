from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import ProjectResult, Project, Institution
from app.schemas import ProjectResultCreate


class ProjectResultService:
    """Service com a lógica de negócio para Resultados de Projeto"""

    @staticmethod
    def create_result(
        db: Session,
        result_data: ProjectResultCreate,
        current_user
    ) -> ProjectResult:
        """Cria um novo resultado de projeto"""
        # Verificar se o projeto existe
        project = Project.get_by_id(db, result_data.project_id)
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
        
        db_result = ProjectResult(**result_data.dict())
        db.add(db_result)
        db.commit()
        db.refresh(db_result)
        return db_result

    @staticmethod
    def get_result_by_id(db: Session, result_id: int) -> ProjectResult:
        """Busca resultado por ID"""
        result = ProjectResult.get_by_id(db, result_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Result not found"
            )
        return result

    @staticmethod
    def list_results_by_project(db: Session, project_id: int) -> List[ProjectResult]:
        """Lista resultados de um projeto"""
        return ProjectResult.get_by_project_id(db, project_id)

    @staticmethod
    def delete_result(
        db: Session,
        result_id: int,
        current_user
    ):
        """Deleta um resultado"""
        result = ProjectResult.get_by_id(db, result_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Result not found"
            )
        
        # Verificar permissões
        project = Project.get_by_id(db, result.project_id)
        institution = Institution.get_by_id(db, project.institution_id)
        if current_user.role.value != "admin" and institution.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        
        db.delete(result)
        db.commit()

