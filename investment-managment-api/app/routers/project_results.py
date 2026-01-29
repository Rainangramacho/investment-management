from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ProjectResultCreate, ProjectResultResponse
from app.controllers.project_result_controller import ProjectResultController

router = APIRouter()


@router.post("/", response_model=ProjectResultResponse, status_code=201)
async def create_project_result(
    result: ProjectResultCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria um novo resultado de projeto"""
    return await ProjectResultController.create_result(result, db, current_user)


@router.get("/project/{project_id}", response_model=List[ProjectResultResponse])
async def list_project_results(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista resultados de um projeto"""
    return await ProjectResultController.list_results_by_project(project_id, db, current_user)


@router.get("/{result_id}", response_model=ProjectResultResponse)
async def get_project_result(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca resultado por ID"""
    return await ProjectResultController.get_result(result_id, db, current_user)


@router.delete("/{result_id}", status_code=204)
async def delete_project_result(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deleta um resultado"""
    await ProjectResultController.delete_result(result_id, db, current_user)

