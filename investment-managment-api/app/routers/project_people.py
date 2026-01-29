from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectPersonCreate, ProjectPersonResponse
from app.controllers.project_person_controller import ProjectPersonController

router = APIRouter()


@router.post("/", response_model=ProjectPersonResponse, status_code=201)
async def create_project_person(
    person: ProjectPersonCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria uma nova pessoa de projeto"""
    return await ProjectPersonController.create_person(person, db, current_user)


@router.get("/project/{project_id}", response_model=List[ProjectPersonResponse])
async def list_project_people(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista pessoas de um projeto"""
    return await ProjectPersonController.list_people_by_project(project_id, db, current_user)


@router.get("/{person_id}", response_model=ProjectPersonResponse)
async def get_project_person(
    person_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca pessoa por ID"""
    return await ProjectPersonController.get_person(person_id, db, current_user)


@router.delete("/{person_id}", status_code=204)
async def delete_project_person(
    person_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deleta uma pessoa"""
    await ProjectPersonController.delete_person(person_id, db, current_user)

