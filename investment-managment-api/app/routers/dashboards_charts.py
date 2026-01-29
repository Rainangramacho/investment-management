from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.database import get_db
from app.models import (
    Project, Investment, Debit, User, Investor, Institution
)
from app.auth import get_current_user

router = APIRouter()


@router.get("/investor/charts/investments-by-month")
async def get_investments_by_month(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de investimentos agrupados por mês para gráfico"""
    investor = db.query(Investor).filter(Investor.user_id == current_user.id).first()
    if not investor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Investor profile not found"
        )
    
    # Buscar investimentos dos últimos 12 meses
    twelve_months_ago = datetime.now() - timedelta(days=365)
    investments = db.query(Investment).filter(
        Investment.investor_id == investor.id,
        Investment.investment_date >= twelve_months_ago
    ).all()
    
    # Agrupar por mês
    monthly_data = {}
    for inv in investments:
        month_key = inv.investment_date.strftime("%Y-%m")
        if month_key not in monthly_data:
            monthly_data[month_key] = 0
        monthly_data[month_key] += float(inv.amount)
    
    # Formatar para o gráfico
    result = [
        {"month": key, "amount": value}
        for key, value in sorted(monthly_data.items())
    ]
    
    return result


@router.get("/investor/charts/investments-by-project")
async def get_investments_by_project(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de investimentos agrupados por projeto para gráfico"""
    investor = db.query(Investor).filter(Investor.user_id == current_user.id).first()
    if not investor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Investor profile not found"
        )
    
    investments = db.query(Investment).filter(
        Investment.investor_id == investor.id
    ).all()
    
    # Agrupar por projeto
    project_data = {}
    for inv in investments:
        project = db.query(Project).filter(Project.id == inv.project_id).first()
        if project:
            if project.name not in project_data:
                project_data[project.name] = 0
            project_data[project.name] += float(inv.amount)
    
    # Formatar para o gráfico
    result = [
        {"name": name, "value": value}
        for name, value in project_data.items()
    ]
    
    return result


@router.get("/institution/charts/investments-by-month")
async def get_institution_investments_by_month(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de investimentos recebidos agrupados por mês para gráfico"""
    institution = db.query(Institution).filter(Institution.user_id == current_user.id).first()
    if not institution:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Institution profile not found"
        )
    
    # Buscar projetos da instituição
    projects = db.query(Project).filter(Project.institution_id == institution.id).all()
    project_ids = [p.id for p in projects]
    
    if not project_ids:
        return []
    
    # Buscar investimentos dos últimos 12 meses
    twelve_months_ago = datetime.now() - timedelta(days=365)
    investments = db.query(Investment).filter(
        Investment.project_id.in_(project_ids),
        Investment.investment_date >= twelve_months_ago
    ).all()
    
    # Agrupar por mês
    monthly_data = {}
    for inv in investments:
        month_key = inv.investment_date.strftime("%Y-%m")
        if month_key not in monthly_data:
            monthly_data[month_key] = 0
        monthly_data[month_key] += float(inv.amount)
    
    # Formatar para o gráfico
    result = [
        {"month": key, "amount": value}
        for key, value in sorted(monthly_data.items())
    ]
    
    return result


@router.get("/institution/charts/debits-by-month")
async def get_debits_by_month(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de débitos agrupados por mês para gráfico"""
    institution = db.query(Institution).filter(Institution.user_id == current_user.id).first()
    if not institution:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Institution profile not found"
        )
    
    # Buscar projetos da instituição
    projects = db.query(Project).filter(Project.institution_id == institution.id).all()
    project_ids = [p.id for p in projects]
    
    if not project_ids:
        return []
    
    # Buscar investimentos dos projetos
    investments = db.query(Investment).filter(Investment.project_id.in_(project_ids)).all()
    investment_ids = [inv.id for inv in investments]
    
    if not investment_ids:
        return []
    
    # Buscar débitos dos últimos 12 meses
    twelve_months_ago = datetime.now() - timedelta(days=365)
    debits = db.query(Debit).filter(
        Debit.investment_id.in_(investment_ids),
        Debit.debit_date >= twelve_months_ago
    ).all()
    
    # Agrupar por mês
    monthly_data = {}
    for deb in debits:
        month_key = deb.debit_date.strftime("%Y-%m")
        if month_key not in monthly_data:
            monthly_data[month_key] = 0
        monthly_data[month_key] += float(deb.amount)
    
    # Formatar para o gráfico
    result = [
        {"month": key, "amount": value}
        for key, value in sorted(monthly_data.items())
    ]
    
    return result


@router.get("/admin/charts/investments-by-month")
async def get_admin_investments_by_month(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de todos os investimentos agrupados por mês para gráfico (Admin)"""
    from app.models import UserRole
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied. Admin role required."
        )
    
    # Buscar investimentos dos últimos 12 meses
    twelve_months_ago = datetime.now() - timedelta(days=365)
    investments = db.query(Investment).filter(
        Investment.investment_date >= twelve_months_ago
    ).all()
    
    # Agrupar por mês
    monthly_data = {}
    for inv in investments:
        month_key = inv.investment_date.strftime("%Y-%m")
        if month_key not in monthly_data:
            monthly_data[month_key] = 0
        monthly_data[month_key] += float(inv.amount)
    
    # Formatar para o gráfico
    result = [
        {"month": key, "amount": value}
        for key, value in sorted(monthly_data.items())
    ]
    
    return result


@router.get("/admin/charts/debits-by-month")
async def get_admin_debits_by_month(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de todos os débitos agrupados por mês para gráfico (Admin)"""
    from app.models import UserRole
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied. Admin role required."
        )
    
    # Buscar débitos dos últimos 12 meses
    twelve_months_ago = datetime.now() - timedelta(days=365)
    debits = db.query(Debit).filter(
        Debit.debit_date >= twelve_months_ago
    ).all()
    
    # Agrupar por mês
    monthly_data = {}
    for deb in debits:
        month_key = deb.debit_date.strftime("%Y-%m")
        if month_key not in monthly_data:
            monthly_data[month_key] = 0
        monthly_data[month_key] += float(deb.amount)
    
    # Formatar para o gráfico
    result = [
        {"month": key, "amount": value}
        for key, value in sorted(monthly_data.items())
    ]
    
    return result


@router.get("/admin/charts/investments-by-project")
async def get_admin_investments_by_project(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retorna dados de investimentos agrupados por projeto para gráfico (Admin)"""
    from app.models import UserRole
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied. Admin role required."
        )
    
    investments = db.query(Investment).all()
    
    # Agrupar por projeto
    project_data = {}
    for inv in investments:
        project = db.query(Project).filter(Project.id == inv.project_id).first()
        if project:
            if project.name not in project_data:
                project_data[project.name] = 0
            project_data[project.name] += float(inv.amount)
    
    # Formatar para o gráfico
    result = [
        {"name": name, "value": value}
        for name, value in project_data.items()
    ]
    
    return result


