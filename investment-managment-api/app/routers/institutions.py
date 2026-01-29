from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import InstitutionCreate, InstitutionResponse
from app.controllers.institution_controller import InstitutionController

router = APIRouter()


@router.post("/", response_model=InstitutionResponse, status_code=201)
async def create_institution(
    institution: InstitutionCreate,
    db: Session = Depends(get_db)
):
    """Cria uma nova instituição"""
    return await InstitutionController.create_institution(institution, db)


@router.get("/", response_model=List[InstitutionResponse])
async def list_institutions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista todas as instituições"""
    return await InstitutionController.list_institutions(skip, limit, db, current_user)


@router.get("/{institution_id}", response_model=InstitutionResponse)
async def get_institution(
    institution_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca instituição por ID"""
    return await InstitutionController.get_institution(institution_id, db, current_user)



