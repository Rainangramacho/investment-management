from typing import Optional
from fastapi import Depends
from sqlalchemy.orm import Session
from datetime import date
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.services.report_service import ReportService


class ReportController:
    """Controller para Relatórios - recebe requests HTTP e chama Services"""

    @staticmethod
    async def get_project_full_report(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> dict:
        """Gera relatório completo de um projeto"""
        return ReportService.get_project_full_report(db, project_id)

    @staticmethod
    async def get_investor_summary_report(
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> dict:
        """Gera relatório resumo do investidor"""
        return ReportService.get_investor_summary_report(db, current_user, start_date, end_date)

    @staticmethod
    async def get_institution_summary_report(
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> dict:
        """Gera relatório resumo da instituição"""
        return ReportService.get_institution_summary_report(db, current_user, start_date, end_date)

    @staticmethod
    async def get_consultant_summary_report(
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> dict:
        """Gera relatório resumo do consultor"""
        return ReportService.get_consultant_summary_report(db, current_user, start_date, end_date)

    @staticmethod
    async def get_admin_summary_report(
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> dict:
        """Gera relatório resumo do admin"""
        return ReportService.get_admin_summary_report(db, current_user, start_date, end_date)

