from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import ProjectPerson, Project, Institution
from app.schemas import ProjectPersonCreate


class ProjectPersonService:
    """Service com a lógica de negócio para Pessoas de Projeto"""

    @staticmethod
    def create_person(
        db: Session,
        person_data: ProjectPersonCreate,
        current_user
    ) -> ProjectPerson:
        """Cria uma nova pessoa de projeto"""
        # Verificar se o projeto existe
        project = Project.get_by_id(db, person_data.project_id)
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
        
        db_person = ProjectPerson(**person_data.dict())
        db.add(db_person)
        db.commit()
        db.refresh(db_person)
        return db_person

    @staticmethod
    def get_person_by_id(db: Session, person_id: int) -> ProjectPerson:
        """Busca pessoa por ID"""
        person = ProjectPerson.get_by_id(db, person_id)
        if not person:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Person not found"
            )
        return person

    @staticmethod
    def list_people_by_project(db: Session, project_id: int) -> List[ProjectPerson]:
        """Lista pessoas de um projeto"""
        return ProjectPerson.get_by_project_id(db, project_id)

    @staticmethod
    def delete_person(
        db: Session,
        person_id: int,
        current_user
    ):
        """Deleta uma pessoa"""
        person = ProjectPerson.get_by_id(db, person_id)
        if not person:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Person not found"
            )
        
        # Verificar permissões
        project = Project.get_by_id(db, person.project_id)
        institution = Institution.get_by_id(db, project.institution_id)
        if current_user.role.value != "admin" and institution.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        
        db.delete(person)
        db.commit()

