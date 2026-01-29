from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import Project, Institution
from app.schemas import ProjectCreate, ProjectUpdate


class ProjectService:
    """Service com a lógica de negócio para Projetos"""

    @staticmethod
    def create_project(
        db: Session,
        project_data: ProjectCreate,
        current_user
    ) -> Project:
        """
        Cria um novo projeto
        Lógica de negócio: validações e criação
        """
        # Validações
        if project_data.budget <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Budget must be greater than zero"
            )
        
        if not project_data.name or not project_data.name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Project name is required"
            )
        
        # Validar datas
        if project_data.start_date and project_data.end_date:
            if project_data.end_date < project_data.start_date:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="End date cannot be before start date"
                )
        
        # Verificar se a instituição existe
        institution = Institution.get_by_id(db, project_data.institution_id)
        if not institution:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Institution not found"
            )
        
        # Verificar se o usuário tem permissão (deve ser da instituição ou admin)
        if current_user.role.value != "admin" and institution.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        
        try:
            db_project = Project(**project_data.dict())
            db.add(db_project)
            db.commit()
            db.refresh(db_project)
            return db_project
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating project: {str(e)}"
            )

    @staticmethod
    def get_project_by_id(db: Session, project_id: int) -> Project:
        """Busca projeto por ID"""
        project = Project.get_by_id(db, project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        return project

    @staticmethod
    def list_projects(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        institution_id: Optional[int] = None
    ) -> List[Project]:
        """Lista projetos com filtro opcional por instituição"""
        return Project.get_all(db, skip=skip, limit=limit, institution_id=institution_id)

    @staticmethod
    def update_project(
        db: Session,
        project_id: int,
        project_update: ProjectUpdate,
        current_user
    ) -> Project:
        """Atualiza um projeto"""
        project = Project.get_by_id(db, project_id)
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
        
        update_data = project_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(project, field, value)
        
        db.commit()
        db.refresh(project)
        return project

    @staticmethod
    def delete_project(
        db: Session,
        project_id: int,
        current_user
    ):
        """Deleta um projeto"""
        project = Project.get_by_id(db, project_id)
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
        
        db.delete(project)
        db.commit()

