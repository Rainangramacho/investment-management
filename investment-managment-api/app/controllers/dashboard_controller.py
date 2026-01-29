from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import DashboardProjectSummary
from app.services.dashboard_service import DashboardService


class DashboardController:
    """Controller para Dashboards - recebe requests HTTP e chama Services"""

    @staticmethod
    async def get_project_dashboard(
        project_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> DashboardProjectSummary:
        """Busca dashboard de um projeto"""
        return DashboardService.get_project_dashboard(db, project_id)

    @staticmethod
    async def get_investor_dashboard(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[dict]:
        """Busca dashboard do investidor"""
        return DashboardService.get_investor_dashboard(db, current_user)

    @staticmethod
    async def get_institution_dashboard(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[dict]:
        """Busca dashboard da instituição"""
        return DashboardService.get_institution_dashboard(db, current_user)

    @staticmethod
    async def get_admin_dashboard(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[dict]:
        """Busca dashboard do admin"""
        return DashboardService.get_admin_dashboard(db, current_user)

    @staticmethod
    async def get_consultant_dashboard(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> List[dict]:
        """Busca dashboard do consultor"""
        return DashboardService.get_consultant_dashboard(db, current_user)

