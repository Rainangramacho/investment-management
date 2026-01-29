from typing import Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.controllers.report_controller import ReportController

router = APIRouter()


@router.get("/project/{project_id}/full")
async def get_project_full_report(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Gera relatório completo de um projeto"""
    return await ReportController.get_project_full_report(project_id, db, current_user)


@router.get("/investor/summary")
async def get_investor_summary_report(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Gera relatório resumo do investidor"""
    return await ReportController.get_investor_summary_report(start_date, end_date, db, current_user)


@router.get("/institution/summary")
async def get_institution_summary_report(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Gera relatório resumo da instituição"""
    return await ReportController.get_institution_summary_report(start_date, end_date, db, current_user)


@router.get("/consultant/summary")
async def get_consultant_summary_report(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Gera relatório resumo do consultor"""
    return await ReportController.get_consultant_summary_report(start_date, end_date, db, current_user)


@router.get("/admin/summary")
async def get_admin_summary_report(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Gera relatório resumo do admin"""
    return await ReportController.get_admin_summary_report(start_date, end_date, db, current_user)



