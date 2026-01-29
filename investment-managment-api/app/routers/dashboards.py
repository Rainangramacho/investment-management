from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import DashboardProjectSummary
from app.controllers.dashboard_controller import DashboardController

router = APIRouter()


@router.get("/projects/{project_id}", response_model=DashboardProjectSummary)
async def get_project_dashboard(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca dashboard de um projeto"""
    return await DashboardController.get_project_dashboard(project_id, db, current_user)


@router.get("/investor/my-projects")
async def get_my_investments_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca dashboard do investidor"""
    return await DashboardController.get_investor_dashboard(db, current_user)


@router.get("/institution/my-projects")
async def get_institution_projects_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca dashboard da instituição"""
    return await DashboardController.get_institution_dashboard(db, current_user)


@router.get("/admin/all-projects")
async def get_admin_all_projects_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca dashboard do admin"""
    return await DashboardController.get_admin_dashboard(db, current_user)


@router.get("/consultant/my-projects")
async def get_consultant_projects_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca dashboard do consultor"""
    return await DashboardController.get_consultant_dashboard(db, current_user)


