from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, UploadFile
from app.models import Debit, Investment, Investor, UserRole
import os
import shutil
from datetime import datetime

UPLOAD_DIR = "uploads/debits"


class DebitService:
    """Service com a lógica de negócio para Débitos"""

    @staticmethod
    def create_debit(
        db: Session,
        investment_id: int,
        amount: float,
        description: str,
        current_user,
        invoice_file: Optional[UploadFile] = None
    ) -> Debit:
        """
        Cria um novo débito
        Lógica de negócio: validações e criação
        Permissões: Admin ou o investidor dono do investimento
        """
        # Validações
        if amount <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Amount must be greater than zero"
            )
        
        if not description or not description.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Description is required"
            )
        
        # Verificar se o investimento existe
        investment = Investment.get_by_id(db, investment_id)
        if not investment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Investment not found"
            )
        
        # Verificar permissões: admin ou o investidor dono do investimento
        investor = Investor.get_by_user_id(db, current_user.id)
        if current_user.role != UserRole.ADMIN:
            if not investor:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only investors and admins can create debits"
                )
            if investment.investor_id != investor.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You can only create debits for your own investments"
                )
        
        invoice_file_path = None
        try:
            # Processar upload do arquivo da nota fiscal se fornecido
            if invoice_file:
                # Criar diretório se não existir
                os.makedirs(UPLOAD_DIR, exist_ok=True)
                
                # Validar extensão do arquivo
                allowed_extensions = {'.pdf', '.jpg', '.jpeg', '.png', '.doc', '.docx'}
                file_extension = os.path.splitext(invoice_file.filename)[1].lower()
                if file_extension not in allowed_extensions:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"File type not allowed. Allowed types: {', '.join(allowed_extensions)}"
                    )
                
                # Salvar arquivo
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                safe_description = description.replace('/', '_').replace('\\', '_').replace(' ', '_')[:50]
                filename = f"{investment_id}_{safe_description}_{timestamp}{file_extension}"
                invoice_file_path = os.path.join(UPLOAD_DIR, filename)
                
                with open(invoice_file_path, "wb") as buffer:
                    shutil.copyfileobj(invoice_file.file, buffer)
            
            db_debit = Debit(
                investment_id=investment_id,
                amount=amount,
                description=description.strip(),
                invoice_file_path=invoice_file_path
            )
            db.add(db_debit)
            db.commit()
            db.refresh(db_debit)
            # Carregar relacionamentos para incluir na resposta
            db_debit = Debit.get_by_id(db, db_debit.id, load_investment=True)
            return db_debit
        except HTTPException:
            # Se houver erro HTTP, fazer rollback e remover arquivo se foi criado
            db.rollback()
            if invoice_file_path and os.path.exists(invoice_file_path):
                try:
                    os.remove(invoice_file_path)
                except:
                    pass
            raise
        except Exception as e:
            # Se houver outro erro, fazer rollback e remover arquivo se foi criado
            db.rollback()
            if invoice_file_path and os.path.exists(invoice_file_path):
                try:
                    os.remove(invoice_file_path)
                except:
                    pass
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error creating debit: {str(e)}"
            )

    @staticmethod
    def update_debit_invoice(
        db: Session,
        debit_id: int,
        invoice_file: UploadFile,
        current_user
    ) -> Debit:
        """Atualiza a nota fiscal de um débito
        Permissões: Admin ou o investidor dono do investimento
        """
        debit = Debit.get_by_id(db, debit_id)
        if not debit:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Debit not found"
            )
        
        # Verificar permissões
        investment = Investment.get_by_id(db, debit.investment_id)
        investor = Investor.get_by_user_id(db, current_user.id)
        if current_user.role != UserRole.ADMIN:
            if not investor:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only investors and admins can update debits"
                )
            if investment.investor_id != investor.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You can only update debits for your own investments"
                )
        
        invoice_file_path = None
        old_file_path = debit.invoice_file_path
        
        try:
            # Criar diretório se não existir
            os.makedirs(UPLOAD_DIR, exist_ok=True)
            
            # Validar extensão do arquivo
            allowed_extensions = {'.pdf', '.jpg', '.jpeg', '.png', '.doc', '.docx'}
            file_extension = os.path.splitext(invoice_file.filename)[1].lower()
            if file_extension not in allowed_extensions:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"File type not allowed. Allowed types: {', '.join(allowed_extensions)}"
                )
            
            # Salvar novo arquivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_description = debit.description.replace('/', '_').replace('\\', '_').replace(' ', '_')[:50]
            filename = f"{debit.investment_id}_{safe_description}_{timestamp}{file_extension}"
            invoice_file_path = os.path.join(UPLOAD_DIR, filename)
            
            with open(invoice_file_path, "wb") as buffer:
                shutil.copyfileobj(invoice_file.file, buffer)
            
            # Atualizar caminho do arquivo
            debit.invoice_file_path = invoice_file_path
            db.commit()
            db.refresh(debit)
            
            # Remover arquivo antigo se existir
            if old_file_path and os.path.exists(old_file_path):
                try:
                    os.remove(old_file_path)
                except:
                    pass
            
            # Carregar relacionamentos
            debit = Debit.get_by_id(db, debit.id, load_investment=True)
            return debit
        except HTTPException:
            db.rollback()
            if invoice_file_path and os.path.exists(invoice_file_path):
                try:
                    os.remove(invoice_file_path)
                except:
                    pass
            raise
        except Exception as e:
            db.rollback()
            if invoice_file_path and os.path.exists(invoice_file_path):
                try:
                    os.remove(invoice_file_path)
                except:
                    pass
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error updating debit invoice: {str(e)}"
            )

    @staticmethod
    def get_debit_by_id(db: Session, debit_id: int) -> Debit:
        """Busca débito por ID"""
        debit = Debit.get_by_id(db, debit_id, load_investment=True)
        if not debit:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Debit not found"
            )
        return debit

    @staticmethod
    def list_debits(
        db: Session,
        investment_id: int,
        skip: int = 0,
        limit: int = 100,
        description: Optional[str] = None
    ) -> dict:
        """Lista débitos de um investimento com paginação e busca, retorna debits, total e total_amount"""
        debits = Debit.get_by_investment_id(
            db,
            investment_id,
            skip=skip,
            limit=limit,
            description=description
        )
        total = Debit.count_by_investment_id(db, investment_id, description)
        # Calcular total de débitos (soma dos valores) independente da paginação
        total_amount = Debit.get_total_by_investment_id(db, investment_id)
        return {
            "debits": debits,
            "total": total,
            "total_amount": total_amount
        }

    @staticmethod
    def delete_debit(
        db: Session,
        debit_id: int,
        current_user
    ):
        """Deleta um débito
        Permissões: Admin ou o investidor dono do investimento
        """
        debit = Debit.get_by_id(db, debit_id)
        if not debit:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Debit not found"
            )
        
        # Verificar permissões
        investment = Investment.get_by_id(db, debit.investment_id)
        investor = Investor.get_by_user_id(db, current_user.id)
        if current_user.role != UserRole.ADMIN:
            if not investor:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only investors and admins can delete debits"
                )
            if investment.investor_id != investor.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You can only delete debits for your own investments"
                )
        
        # Remover arquivo se existir
        if debit.invoice_file_path and os.path.exists(debit.invoice_file_path):
            try:
                os.remove(debit.invoice_file_path)
            except:
                pass
        
        db.delete(debit)
        db.commit()

