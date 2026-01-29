from fastapi import APIRouter, HTTPException
import sys
import os

# Adicionar o diretório raiz ao path para importar seed_data
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

router = APIRouter()


@router.post("/seed")
async def run_seed():
    """
    Endpoint para popular o banco de dados com dados mockados.
    ATENÇÃO: Este endpoint limpa todos os dados existentes antes de criar os novos.
    """
    try:
        # Importar aqui para evitar problemas de importação circular
        from app.seed_data import seed_database
        seed_database()
        return {
            "message": "Dados mockados criados com sucesso!",
            "login_data": {
                "investors": [
                    {"email": "investidor1@email.com", "password": "senha123"},
                    {"email": "investidor2@email.com", "password": "senha123"}
                ],
                "institutions": [
                    {"email": "instituicao1@email.com", "password": "senha123"},
                    {"email": "instituicao2@email.com", "password": "senha123"}
                ],
                "admin": {
                    "email": "admin@email.com",
                    "password": "admin123"
                }
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao criar dados mockados: {str(e)}")

