from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import ConsultantCreate, ConsultantResponse
from app.controllers.consultant_controller import ConsultantController

router = APIRouter()


@router.post("/", response_model=ConsultantResponse, status_code=201)
async def create_consultant(
    consultant: ConsultantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria um novo consultor"""
    return await ConsultantController.create_consultant(consultant, db, current_user)


@router.get("/", response_model=List[ConsultantResponse])
async def list_consultants(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista consultores"""
    return await ConsultantController.list_consultants(skip, limit, db, current_user)


@router.get("/{consultant_id}", response_model=ConsultantResponse)
async def get_consultant(
    consultant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca consultor por ID"""
    return await ConsultantController.get_consultant(consultant_id, db, current_user)


@router.get("/me/profile", response_model=ConsultantResponse)
async def get_my_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca perfil do consultor logado"""
    return await ConsultantController.get_my_profile(db, current_user)


@router.delete("/{consultant_id}", status_code=204)
async def delete_consultant(
    consultant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deleta consultor"""
    await ConsultantController.delete_consultant(consultant_id, db, current_user)

