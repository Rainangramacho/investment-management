from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectActivityCreate, ProjectActivityResponse
from app.controllers.project_activity_controller import ProjectActivityController

router = APIRouter()


@router.post("/", response_model=ProjectActivityResponse, status_code=201)
async def create_project_activity(
    activity: ProjectActivityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria uma nova atividade de projeto"""
    return await ProjectActivityController.create_activity(activity, db, current_user)


@router.get("/project/{project_id}", response_model=List[ProjectActivityResponse])
async def list_project_activities(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista atividades de um projeto"""
    return await ProjectActivityController.list_activities_by_project(project_id, db, current_user)


@router.get("/{activity_id}", response_model=ProjectActivityResponse)
async def get_project_activity(
    activity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca atividade por ID"""
    return await ProjectActivityController.get_activity(activity_id, db, current_user)


@router.delete("/{activity_id}", status_code=204)
async def delete_project_activity(
    activity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deleta uma atividade"""
    await ProjectActivityController.delete_activity(activity_id, db, current_user)

