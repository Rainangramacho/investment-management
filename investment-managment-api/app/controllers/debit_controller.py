from typing import List, Optional
from fastapi import Depends, UploadFile, File
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import get_current_user
from app.schemas import DebitResponse, DebitCreate, DebitListResponse
from app.services.debit_service import DebitService


class DebitController:
    """Controller para Débitos - recebe requests HTTP e chama Services"""

    @staticmethod
    async def create_debit(
        investment_id: int,
        amount: float,
        description: str,
        invoice_file: Optional[UploadFile] = File(None),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> DebitResponse:
        """Cria um novo débito"""
        return DebitService.create_debit(
            db,
            investment_id,
            amount,
            description,
            current_user,
            invoice_file
        )

    @staticmethod
    async def list_debits(
        investment_id: int,
        skip: int = 0,
        limit: int = 100,
        description: Optional[str] = None,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> DebitListResponse:
        """Lista débitos de um investimento com total para paginação"""
        result = DebitService.list_debits(
            db,
            investment_id,
            skip=skip,
            limit=limit,
            description=description
        )
        return DebitListResponse(**result)

    @staticmethod
    async def get_debit(
        debit_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> DebitResponse:
        """Busca débito por ID"""
        return DebitService.get_debit_by_id(db, debit_id)

    @staticmethod
    async def update_debit_invoice(
        debit_id: int,
        invoice_file: UploadFile = File(...),
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> DebitResponse:
        """Atualiza a nota fiscal de um débito"""
        return DebitService.update_debit_invoice(db, debit_id, invoice_file, current_user)

    @staticmethod
    async def delete_debit(
        debit_id: int,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ):
        """Deleta um débito"""
        DebitService.delete_debit(db, debit_id, current_user)
        return None

