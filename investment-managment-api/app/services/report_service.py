from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, date
from app.models import (
    Project, Investment, Debit, ProjectActivity, ProjectPerson, ProjectResult,
    User, Investor, Institution, Consultant, UserRole
)


class ReportService:
    """Service com a lógica de negócio para Relatórios"""

    @staticmethod
    def get_project_full_report(db: Session, project_id: int) -> dict:
        """Gera relatório completo de um projeto"""
        project = Project.get_by_id(db, project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        institution = Institution.get_by_id(db, project.institution_id)
        investments = Investment.get_by_project(db, project_id)
        total_invested = sum(inv.amount for inv in investments)
        
        investment_ids = [inv.id for inv in investments]
        total_debits = Debit.get_total_by_investment_ids(db, investment_ids)
        net_invested = total_invested - total_debits
        
        activities = ProjectActivity.get_by_project_id(db, project_id)
        people = ProjectPerson.get_by_project_id(db, project_id)
        results = ProjectResult.get_by_project_id(db, project_id)
        
        return {
            "project": project,
            "institution": institution,
            "investments": investments,
            "total_invested": total_invested,
            "total_debits": total_debits,
            "net_invested": net_invested,
            "activities": activities,
            "people": people,
            "results": results,
            "generated_at": datetime.now()
        }

    @staticmethod
    def get_investor_summary_report(
        db: Session,
        current_user: User,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None
    ) -> dict:
        """Gera relatório resumo do investidor"""
        investor = Investor.get_by_user_id(db, current_user.id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor profile not found"
            )
        
        investments = Investment.get_by_investor(
            db,
            investor.id,
            start_date=start_date,
            end_date=end_date
        )
        total_invested = sum(inv.amount for inv in investments)
        
        # Agrupar por projeto
        projects_summary = {}
        for inv in investments:
            project = Project.get_by_id(db, inv.project_id)
            if project:
                if project.id not in projects_summary:
                    projects_summary[project.id] = {
                        "project": project,
                        "total_invested": 0,
                        "investments": []
                    }
                projects_summary[project.id]["total_invested"] += inv.amount
                projects_summary[project.id]["investments"].append(inv)
        
        return {
            "investor": investor,
            "total_investments": len(investments),
            "total_invested": total_invested,
            "projects": list(projects_summary.values()),
            "period": {
                "start_date": start_date,
                "end_date": end_date
            },
            "generated_at": datetime.now()
        }

    @staticmethod
    def get_institution_summary_report(
        db: Session,
        current_user: User,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None
    ) -> dict:
        """Gera relatório resumo da instituição"""
        institution = Institution.get_by_user_id(db, current_user.id)
        if not institution:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Institution profile not found"
            )
        
        projects = Project.get_by_institution_id(db, institution.id)
        
        # Filtrar por data se fornecido
        if start_date or end_date:
            filtered_projects = []
            for project in projects:
                if project.start_date:
                    if start_date and project.start_date < start_date:
                        continue
                    if end_date and project.start_date > end_date:
                        continue
                filtered_projects.append(project)
            projects = filtered_projects
        
        projects_summary = []
        total_received = 0.0
        
        for project in projects:
            investments = Investment.get_by_project(db, project.id)
            project_total = sum(inv.amount for inv in investments)
            total_received += project_total
            
            investment_ids = [inv.id for inv in investments]
            total_debits = Debit.get_total_by_investment_ids(db, investment_ids)
            net_invested = project_total - total_debits
            
            activities_count = Project.get_activities_count(db, project.id)
            people_count = Project.get_people_count(db, project.id)
            results_count = Project.get_results_count(db, project.id)
            
            projects_summary.append({
                "project": project,
                "total_invested": project_total,
                "total_debits": total_debits,
                "net_invested": net_invested,
                "activities_count": activities_count,
                "people_count": people_count,
                "results_count": results_count
            })
        
        return {
            "institution": institution,
            "total_projects": len(projects),
            "total_received": total_received,
            "projects": projects_summary,
            "period": {
                "start_date": start_date,
                "end_date": end_date
            },
            "generated_at": datetime.now()
        }

    @staticmethod
    def get_consultant_summary_report(
        db: Session,
        current_user: User,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None
    ) -> dict:
        """Gera relatório resumo do consultor"""
        if current_user.role != UserRole.CONSULTANT:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied. Consultant role required."
            )
        
        consultant = Consultant.get_by_user_id(db, current_user.id)
        if not consultant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Consultant profile not found"
            )
        
        investments = Investment.get_by_investor(
            db,
            consultant.investor_id,
            start_date=start_date,
            end_date=end_date
        )
        
        project_ids = list(set([inv.project_id for inv in investments]))
        if not project_ids:
            return {
                "consultant": consultant,
                "total_projects": 0,
                "total_invested": 0.0,
                "projects": [],
                "period": {
                    "start_date": start_date,
                    "end_date": end_date
                },
                "generated_at": datetime.now()
            }
        
        projects = [Project.get_by_id(db, pid) for pid in project_ids if Project.get_by_id(db, pid)]
        
        projects_summary = []
        total_invested = 0.0
        
        for project in projects:
            project_investments = [inv for inv in investments if inv.project_id == project.id]
            investor_investment = sum(inv.amount for inv in project_investments)
            total_invested += investor_investment
            
            all_investments = Investment.get_by_project(db, project.id)
            project_total = sum(inv.amount for inv in all_investments)
            
            investment_ids = [inv.id for inv in project_investments]
            total_debits = Debit.get_total_by_investment_ids(db, investment_ids)
            net_invested = project_total - total_debits
            
            activities_count = Project.get_activities_count(db, project.id)
            people_count = Project.get_people_count(db, project.id)
            results_count = Project.get_results_count(db, project.id)
            
            projects_summary.append({
                "project": project,
                "investor_investment": investor_investment,
                "total_invested": project_total,
                "total_debits": total_debits,
                "net_invested": net_invested,
                "activities_count": activities_count,
                "people_count": people_count,
                "results_count": results_count
            })
        
        return {
            "consultant": consultant,
            "total_projects": len(projects),
            "total_invested": total_invested,
            "projects": projects_summary,
            "period": {
                "start_date": start_date,
                "end_date": end_date
            },
            "generated_at": datetime.now()
        }

    @staticmethod
    def get_admin_summary_report(
        db: Session,
        current_user: User,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None
    ) -> dict:
        """Gera relatório resumo do admin"""
        if current_user.role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied. Admin role required."
            )
        
        projects = Project.get_all(db)
        
        # Filtrar por data se fornecido
        if start_date or end_date:
            filtered_projects = []
            for project in projects:
                if project.start_date:
                    if start_date and project.start_date < start_date:
                        continue
                    if end_date and project.start_date > end_date:
                        continue
                filtered_projects.append(project)
            projects = filtered_projects
        
        projects_summary = []
        total_invested = 0.0
        total_debits = 0.0
        
        for project in projects:
            investments = Investment.get_by_project(db, project.id)
            project_total = sum(inv.amount for inv in investments)
            total_invested += project_total
            
            investment_ids = [inv.id for inv in investments]
            project_debits = Debit.get_total_by_investment_ids(db, investment_ids)
            total_debits += project_debits
            
            activities_count = Project.get_activities_count(db, project.id)
            people_count = Project.get_people_count(db, project.id)
            results_count = Project.get_results_count(db, project.id)
            
            projects_summary.append({
                "project": project,
                "total_invested": project_total,
                "total_debits": project_debits,
                "net_invested": project_total - project_debits,
                "activities_count": activities_count,
                "people_count": people_count,
                "results_count": results_count
            })
        
        return {
            "total_projects": len(projects),
            "total_invested": total_invested,
            "total_debits": total_debits,
            "net_invested": total_invested - total_debits,
            "projects": projects_summary,
            "period": {
                "start_date": start_date,
                "end_date": end_date
            },
            "generated_at": datetime.now()
        }

