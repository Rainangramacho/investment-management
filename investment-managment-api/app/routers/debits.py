from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import DebitResponse, DebitListResponse
from app.controllers.debit_controller import DebitController

router = APIRouter()


@router.post("/", response_model=DebitResponse, status_code=201)
async def create_debit(
    investment_id: int = Form(...),
    amount: float = Form(...),
    description: str = Form(...),
    invoice_file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Cria um novo débito"""
    return await DebitController.create_debit(
        investment_id,
        amount,
        description,
        invoice_file,
        db,
        current_user
    )


@router.get("/investment/{investment_id}", response_model=DebitListResponse)
async def list_debits(
    investment_id: int,
    skip: int = 0,
    limit: int = 100,
    description: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lista débitos de um investimento com paginação e busca por descrição"""
    return await DebitController.list_debits(
        investment_id,
        skip,
        limit,
        description,
        db,
        current_user
    )


@router.get("/{debit_id}", response_model=DebitResponse)
async def get_debit(
    debit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Busca débito por ID"""
    return await DebitController.get_debit(debit_id, db, current_user)


@router.put("/{debit_id}/invoice", response_model=DebitResponse)
async def update_debit_invoice(
    debit_id: int,
    invoice_file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Atualiza a nota fiscal de um débito"""
    return await DebitController.update_debit_invoice(debit_id, invoice_file, db, current_user)


@router.delete("/{debit_id}", status_code=204)
async def delete_debit(
    debit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deleta um débito"""
    await DebitController.delete_debit(debit_id, db, current_user)

