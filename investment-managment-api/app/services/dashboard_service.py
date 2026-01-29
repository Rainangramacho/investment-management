from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import (
    Project, Investment, Debit, ProjectActivity, ProjectPerson, ProjectResult,
    User, Investor, Institution, Consultant, UserRole
)
from app.schemas import DashboardProjectSummary


class DashboardService:
    """Service com a lógica de negócio para Dashboards"""

    @staticmethod
    def get_project_dashboard(db: Session, project_id: int) -> DashboardProjectSummary:
        """Busca dashboard de um projeto específico"""
        project = Project.get_by_id(db, project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        total_invested = Project.get_total_invested(db, project_id)
        total_debits = Project.get_total_debits(db, project_id)
        net_invested = Project.get_net_invested(db, project_id)
        activities_count = Project.get_activities_count(db, project_id)
        people_count = Project.get_people_count(db, project_id)
        results_count = Project.get_results_count(db, project_id)
        
        return DashboardProjectSummary(
            project=project,
            total_invested=float(total_invested),
            total_debits=float(total_debits),
            net_invested=float(net_invested),
            activities_count=activities_count,
            people_count=people_count,
            results_count=results_count
        )

    @staticmethod
    def get_investor_dashboard(db: Session, current_user: User) -> List[dict]:
        """Busca dashboard do investidor logado"""
        investor = Investor.get_by_user_id(db, current_user.id)
        if not investor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investor profile not found"
            )
        
        investments = Investment.get_by_investor(db, investor.id)
        
        projects_summary = []
        for investment in investments:
            project = Project.get_by_id(db, investment.project_id)
            if project:
                try:
                    total_invested = Project.get_total_invested(db, project.id)
                    total_debits = Project.get_total_debits(db, project.id)
                    net_invested = Project.get_net_invested(db, project.id)
                    activities_count = Project.get_activities_count(db, project.id)
                    people_count = Project.get_people_count(db, project.id)
                    results_count = Project.get_results_count(db, project.id)
                    
                    projects_summary.append({
                        "project": project,
                        "my_investment": float(investment.amount),
                        "total_invested": float(total_invested),
                        "total_debits": float(total_debits),
                        "net_invested": float(net_invested),
                        "activities_count": int(activities_count),
                        "people_count": int(people_count),
                        "results_count": int(results_count)
                    })
                except Exception as e:
                    print(f"Error processing project {project.id}: {str(e)}")
                    continue
        
        return projects_summary

    @staticmethod
    def get_institution_dashboard(db: Session, current_user: User) -> List[dict]:
        """Busca dashboard da instituição logada"""
        institution = Institution.get_by_user_id(db, current_user.id)
        if not institution:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Institution profile not found"
            )
        
        projects = Project.get_by_institution_id(db, institution.id)
        
        projects_summary = []
        for project in projects:
            try:
                total_invested = Project.get_total_invested(db, project.id)
                total_debits = Project.get_total_debits(db, project.id)
                net_invested = Project.get_net_invested(db, project.id)
                activities_count = Project.get_activities_count(db, project.id)
                people_count = Project.get_people_count(db, project.id)
                results_count = Project.get_results_count(db, project.id)
                
                projects_summary.append({
                    "project": project,
                    "total_invested": float(total_invested),
                    "total_debits": float(total_debits),
                    "net_invested": float(net_invested),
                    "activities_count": int(activities_count),
                    "people_count": int(people_count),
                    "results_count": int(results_count)
                })
            except Exception as e:
                print(f"Error processing project {project.id}: {str(e)}")
                continue
        
        return projects_summary

    @staticmethod
    def get_admin_dashboard(db: Session, current_user: User) -> List[dict]:
        """Busca dashboard do admin - todos os projetos"""
        if current_user.role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied. Admin role required."
            )
        
        projects = Project.get_all(db)
        
        projects_summary = []
        for project in projects:
            try:
                total_invested = Project.get_total_invested(db, project.id)
                total_debits = Project.get_total_debits(db, project.id)
                net_invested = Project.get_net_invested(db, project.id)
                activities_count = Project.get_activities_count(db, project.id)
                people_count = Project.get_people_count(db, project.id)
                results_count = Project.get_results_count(db, project.id)
                
                projects_summary.append({
                    "project": project,
                    "total_invested": float(total_invested),
                    "total_debits": float(total_debits),
                    "net_invested": float(net_invested),
                    "activities_count": int(activities_count),
                    "people_count": int(people_count),
                    "results_count": int(results_count)
                })
            except Exception as e:
                print(f"Error processing project {project.id}: {str(e)}")
                continue
        
        return projects_summary

    @staticmethod
    def get_consultant_dashboard(db: Session, current_user: User) -> List[dict]:
        """Busca dashboard do consultor - projetos do investidor que o gerencia"""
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
        
        investments = Investment.get_by_investor(db, consultant.investor_id)
        
        project_ids = list(set([inv.project_id for inv in investments]))
        if not project_ids:
            return []
        
        projects = [Project.get_by_id(db, pid) for pid in project_ids if Project.get_by_id(db, pid)]
        
        projects_summary = []
        for project in projects:
            try:
                investor_investment_query = [inv for inv in investments if inv.project_id == project.id]
                investor_investment = sum(inv.amount for inv in investor_investment_query)
                
                total_invested = Project.get_total_invested(db, project.id)
                
                investor_investment_ids = [inv.id for inv in investor_investment_query]
                total_debits = Debit.get_total_by_investment_ids(db, investor_investment_ids)
                net_invested = total_invested - total_debits
                
                activities_count = Project.get_activities_count(db, project.id)
                people_count = Project.get_people_count(db, project.id)
                results_count = Project.get_results_count(db, project.id)
                
                projects_summary.append({
                    "project": project,
                    "investor_investment": float(investor_investment),
                    "total_invested": float(total_invested),
                    "total_debits": float(total_debits),
                    "net_invested": float(net_invested),
                    "activities_count": int(activities_count),
                    "people_count": int(people_count),
                    "results_count": int(results_count)
                })
            except Exception as e:
                print(f"Error processing project {project.id}: {str(e)}")
                continue
        
        return projects_summary

