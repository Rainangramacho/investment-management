from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import (
    investors,
    institutions,
    consultants,
    projects,
    investments,
    debits,
    dashboards,
    dashboards_charts,
    reports,
    auth,
    project_activities,
    project_people,
    project_results,
    seed
)

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Investment Management API",
    description="API para gerenciamento de investimentos",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth.router, prefix="/api/auth", tags=["Autenticação"])
app.include_router(investors.router, prefix="/api/investors", tags=["Investidores"])
app.include_router(institutions.router, prefix="/api/institutions", tags=["Instituições"])
app.include_router(consultants.router, prefix="/api/consultants", tags=["Consultores"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projetos"])
app.include_router(investments.router, prefix="/api/investments", tags=["Investimentos"])
app.include_router(debits.router, prefix="/api/debits", tags=["Débitos"])
app.include_router(project_activities.router, prefix="/api/project-activities", tags=["Atividades do Projeto"])
app.include_router(project_people.router, prefix="/api/project-people", tags=["Pessoas do Projeto"])
app.include_router(project_results.router, prefix="/api/project-results", tags=["Resultados do Projeto"])
app.include_router(dashboards.router, prefix="/api/dashboards", tags=["Dashboards"])
app.include_router(dashboards_charts.router, prefix="/api/dashboards", tags=["Dashboards - Gráficos"])
app.include_router(reports.router, prefix="/api/reports", tags=["Relatórios"])
app.include_router(seed.router, prefix="/api/seed", tags=["Seed - Dados Mockados"])


@app.get("/")
async def root():
    return {"message": "Investment Management API", "version": "1.0.0"}


@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}



