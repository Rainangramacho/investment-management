from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from typing import List
import enum


class UserRole(str, enum.Enum):
    INVESTOR = "investor"
    INSTITUTION = "institution"
    ADMIN = "admin"
    CONSULTANT = "consultant"


class ProjectStatus(str, enum.Enum):
    PLANNING = "planning"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class InvestmentStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(SQLEnum(UserRole), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    investor_profile = relationship("Investor", back_populates="user", uselist=False)
    institution_profile = relationship("Institution", back_populates="user", uselist=False)
    consultant_profile = relationship("Consultant", back_populates="user", uselist=False)

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_email(cls, db, email: str):
        """Busca usuário por email"""
        return db.query(cls).filter(cls.email == email).first()

    @classmethod
    def get_by_id(cls, db, user_id: int):
        """Busca usuário por ID"""
        return db.query(cls).filter(cls.id == user_id).first()


class Investor(Base):
    __tablename__ = "investors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    cpf_cnpj = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String)
    address = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    user = relationship("User", back_populates="investor_profile")
    investments = relationship("Investment", back_populates="investor")
    consultants = relationship("Consultant", back_populates="investor")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, investor_id: int):
        """Busca investidor por ID"""
        return db.query(cls).filter(cls.id == investor_id).first()

    @classmethod
    def get_by_user_id(cls, db, user_id: int):
        """Busca investidor por user_id"""
        return db.query(cls).filter(cls.user_id == user_id).first()

    @classmethod
    def get_by_cpf_cnpj(cls, db, cpf_cnpj: str):
        """Busca investidor por CPF/CNPJ"""
        return db.query(cls).filter(cls.cpf_cnpj == cpf_cnpj).first()

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100):
        """Lista todos os investidores com paginação"""
        return db.query(cls).offset(skip).limit(limit).all()


class Institution(Base):
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    cnpj = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String)
    address = Column(Text)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    user = relationship("User", back_populates="institution_profile")
    projects = relationship("Project", back_populates="institution")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, institution_id: int):
        """Busca instituição por ID"""
        return db.query(cls).filter(cls.id == institution_id).first()

    @classmethod
    def get_by_user_id(cls, db, user_id: int):
        """Busca instituição por user_id"""
        return db.query(cls).filter(cls.user_id == user_id).first()

    @classmethod
    def get_by_cnpj(cls, db, cnpj: str):
        """Busca instituição por CNPJ"""
        return db.query(cls).filter(cls.cnpj == cnpj).first()

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100):
        """Lista todas as instituições com paginação"""
        return db.query(cls).offset(skip).limit(limit).all()


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    institution_id = Column(Integer, ForeignKey("institutions.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text)
    status = Column(SQLEnum(ProjectStatus), default=ProjectStatus.PLANNING)
    budget = Column(Float, nullable=False)
    start_date = Column(DateTime(timezone=True))
    end_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    institution = relationship("Institution", back_populates="projects")
    investments = relationship("Investment", back_populates="project")
    activities = relationship("ProjectActivity", back_populates="project")
    people = relationship("ProjectPerson", back_populates="project")
    results = relationship("ProjectResult", back_populates="project")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, project_id: int):
        """Busca projeto por ID"""
        return db.query(cls).filter(cls.id == project_id).first()

    @classmethod
    def get_by_institution_id(cls, db, institution_id: int, skip: int = 0, limit: int = 100):
        """Busca projetos por institution_id"""
        return db.query(cls).filter(cls.institution_id == institution_id).offset(skip).limit(limit).all()

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100, institution_id: int = None):
        """Lista todos os projetos com filtro opcional por instituição"""
        query = db.query(cls)
        if institution_id:
            query = query.filter(cls.institution_id == institution_id)
        return query.offset(skip).limit(limit).all()

    @classmethod
    def get_total_invested(cls, db, project_id: int):
        """Calcula total investido em um projeto"""
        from sqlalchemy import func
        return db.query(func.sum(Investment.amount)).filter(
            Investment.project_id == project_id
        ).scalar() or 0.0

    @classmethod
    def get_total_debits(cls, db, project_id: int):
        """Calcula total de débitos de um projeto"""
        from sqlalchemy import func
        # Usar referência direta às classes já definidas no mesmo arquivo
        # Investment e Debit são definidas posteriormente, mas como são usadas aqui, precisamos importar
        from app.models import Debit, Investment
        return db.query(func.sum(Debit.amount)).join(
            Investment, Debit.investment_id == Investment.id
        ).filter(Investment.project_id == project_id).scalar() or 0.0

    @classmethod
    def get_net_invested(cls, db, project_id: int):
        """Calcula valor líquido investido (total investido - débitos)"""
        total_invested = cls.get_total_invested(db, project_id)
        total_debits = cls.get_total_debits(db, project_id)
        return total_invested - total_debits

    @classmethod
    def get_activities_count(cls, db, project_id: int):
        """Conta atividades de um projeto"""
        from sqlalchemy import func
        return db.query(func.count(ProjectActivity.id)).filter(
            ProjectActivity.project_id == project_id
        ).scalar() or 0

    @classmethod
    def get_people_count(cls, db, project_id: int):
        """Conta pessoas de um projeto"""
        from sqlalchemy import func
        return db.query(func.count(ProjectPerson.id)).filter(
            ProjectPerson.project_id == project_id
        ).scalar() or 0

    @classmethod
    def get_results_count(cls, db, project_id: int):
        """Conta resultados de um projeto"""
        from sqlalchemy import func
        return db.query(func.count(ProjectResult.id)).filter(
            ProjectResult.project_id == project_id
        ).scalar() or 0


class Investment(Base):
    __tablename__ = "investments"

    id = Column(Integer, primary_key=True, index=True)
    investor_id = Column(Integer, ForeignKey("investors.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(SQLEnum(InvestmentStatus), default=InvestmentStatus.PENDING)
    investment_date = Column(DateTime(timezone=True), server_default=func.now())
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    investor = relationship("Investor", back_populates="investments")
    project = relationship("Project", back_populates="investments")
    debits = relationship("Debit", back_populates="investment")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, investment_id: int, load_project: bool = False):
        """Busca investimento por ID"""
        query = db.query(cls)
        if load_project:
            from sqlalchemy.orm import joinedload
            query = query.options(joinedload(cls.project))
        return query.filter(cls.id == investment_id).first()

    @classmethod
    def get_by_project_id(cls, db, project_id: int, skip: int = 0, limit: int = 100):
        """Busca investimentos por project_id"""
        return db.query(cls).filter(cls.project_id == project_id).offset(skip).limit(limit).all()

    @classmethod
    def get_by_investor_id(cls, db, investor_id: int, skip: int = 0, limit: int = 100):
        """Busca investimentos por investor_id"""
        return db.query(cls).filter(cls.investor_id == investor_id).offset(skip).limit(limit).all()

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100, project_id: int = None, investor_id: int = None, load_project: bool = False):
        """Lista todos os investimentos com filtros opcionais"""
        from sqlalchemy.orm import joinedload
        query = db.query(cls)
        if load_project:
            query = query.options(joinedload(cls.project))
        if project_id:
            query = query.filter(cls.project_id == project_id)
        if investor_id:
            query = query.filter(cls.investor_id == investor_id)
        return query.offset(skip).limit(limit).all()

    @classmethod
    def count_all(cls, db, project_id: int = None, investor_id: int = None):
        """Conta total de investimentos com os mesmos filtros de get_all"""
        query = db.query(func.count(cls.id))
        if project_id:
            query = query.filter(cls.project_id == project_id)
        if investor_id:
            query = query.filter(cls.investor_id == investor_id)
        return query.scalar() or 0

    @classmethod
    def get_total_invested_sum(cls, db, project_id: int = None, investor_id: int = None):
        """Soma total investido (amount) com os mesmos filtros de get_all"""
        query = db.query(func.sum(cls.amount))
        if project_id:
            query = query.filter(cls.project_id == project_id)
        if investor_id:
            query = query.filter(cls.investor_id == investor_id)
        return query.scalar() or 0.0

    @classmethod
    def get_by_project(cls, db, project_id: int):
        """Busca todos os investimentos de um projeto"""
        return db.query(cls).filter(cls.project_id == project_id).all()

    @classmethod
    def get_by_investor(cls, db, investor_id: int, start_date=None, end_date=None):
        """Busca investimentos de um investidor com filtro de data opcional"""
        query = db.query(cls).filter(cls.investor_id == investor_id)
        if start_date:
            query = query.filter(cls.investment_date >= start_date)
        if end_date:
            query = query.filter(cls.investment_date <= end_date)
        return query.all()

    @classmethod
    def get_total_by_project(cls, db, project_id: int):
        """Calcula total investido em um projeto"""
        from sqlalchemy import func
        return db.query(func.sum(cls.amount)).filter(
            cls.project_id == project_id
        ).scalar() or 0.0


class Debit(Base):
    __tablename__ = "debits"

    id = Column(Integer, primary_key=True, index=True)
    investment_id = Column(Integer, ForeignKey("investments.id"), nullable=False)
    amount = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    invoice_file_path = Column(String, nullable=True)  # Caminho do arquivo da nota fiscal
    debit_date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    investment = relationship("Investment", back_populates="debits")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, debit_id: int, load_investment: bool = False):
        """Busca débito por ID"""
        from sqlalchemy.orm import joinedload
        from app.models import Investment, Project
        query = db.query(cls)
        if load_investment:
            query = query.options(joinedload(cls.investment).joinedload(Investment.project))
        return query.filter(cls.id == debit_id).first()

    @classmethod
    def get_by_investment_id(cls, db, investment_id: int, skip: int = 0, limit: int = 100, description: str = None):
        """Busca débitos por investment_id com busca opcional por descrição"""
        query = db.query(cls).filter(cls.investment_id == investment_id)
        if description:
            query = query.filter(cls.description.ilike(f"%{description}%"))
        return query.order_by(cls.debit_date.desc()).offset(skip).limit(limit).all()
    
    @classmethod
    def count_by_investment_id(cls, db, investment_id: int, description: str = None):
        """Conta total de débitos por investment_id com filtro opcional"""
        from sqlalchemy import func
        query = db.query(func.count(cls.id)).filter(cls.investment_id == investment_id)
        if description:
            query = query.filter(cls.description.ilike(f"%{description}%"))
        return query.scalar() or 0

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100, investment_id: int = None, description: str = None, load_investment: bool = False):
        """Lista todos os débitos com filtros opcionais"""
        from sqlalchemy.orm import joinedload
        from app.models import Investment
        query = db.query(cls)
        if load_investment:
            query = query.options(joinedload(cls.investment).joinedload(Investment.project))
        if investment_id:
            query = query.filter(cls.investment_id == investment_id)
        if description:
            query = query.filter(cls.description.ilike(f"%{description}%"))
        return query.order_by(cls.debit_date.desc()).offset(skip).limit(limit).all()

    @classmethod
    def get_total_by_investment_id(cls, db, investment_id: int):
        """Calcula total de débitos de um investimento"""
        from sqlalchemy import func
        return db.query(func.sum(cls.amount)).filter(
            cls.investment_id == investment_id
        ).scalar() or 0.0

    @classmethod
    def get_total_by_investment_ids(cls, db, investment_ids: List[int]):
        """Calcula total de débitos por lista de investment_ids"""
        from sqlalchemy import func
        if not investment_ids:
            return 0.0
        return db.query(func.sum(cls.amount)).filter(
            cls.investment_id.in_(investment_ids)
        ).scalar() or 0.0


class ProjectActivity(Base):
    __tablename__ = "project_activities"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    activity_date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relacionamentos
    project = relationship("Project", back_populates="activities")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, activity_id: int):
        """Busca atividade por ID"""
        return db.query(cls).filter(cls.id == activity_id).first()

    @classmethod
    def get_by_project_id(cls, db, project_id: int):
        """Busca atividades por project_id ordenadas por data"""
        return db.query(cls).filter(cls.project_id == project_id).order_by(cls.activity_date.desc()).all()


class ProjectPerson(Base):
    __tablename__ = "project_people"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    name = Column(String, nullable=False)
    role = Column(String)
    email = Column(String)
    phone = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relacionamentos
    project = relationship("Project", back_populates="people")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, person_id: int):
        """Busca pessoa por ID"""
        return db.query(cls).filter(cls.id == person_id).first()

    @classmethod
    def get_by_project_id(cls, db, project_id: int):
        """Busca pessoas por project_id"""
        return db.query(cls).filter(cls.project_id == project_id).all()


class ProjectResult(Base):
    __tablename__ = "project_results"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    metric_value = Column(Float)
    metric_unit = Column(String)
    result_date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relacionamentos
    project = relationship("Project", back_populates="results")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, result_id: int):
        """Busca resultado por ID"""
        return db.query(cls).filter(cls.id == result_id).first()

    @classmethod
    def get_by_project_id(cls, db, project_id: int):
        """Busca resultados por project_id ordenados por data"""
        return db.query(cls).filter(cls.project_id == project_id).order_by(cls.result_date.desc()).all()


class Consultant(Base):
    __tablename__ = "consultants"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    investor_id = Column(Integer, ForeignKey("investors.id"), nullable=False)
    phone = Column(String)
    specialty = Column(String)  # Área de especialização
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relacionamentos
    user = relationship("User", back_populates="consultant_profile")
    investor = relationship("Investor", back_populates="consultants")

    # Métodos de query (queries do banco)
    @classmethod
    def get_by_id(cls, db, consultant_id: int):
        """Busca consultor por ID"""
        return db.query(cls).filter(cls.id == consultant_id).first()

    @classmethod
    def get_by_user_id(cls, db, user_id: int):
        """Busca consultor por user_id"""
        return db.query(cls).filter(cls.user_id == user_id).first()

    @classmethod
    def get_by_investor_id(cls, db, investor_id: int, skip: int = 0, limit: int = 100):
        """Busca consultores por investor_id"""
        return db.query(cls).filter(cls.investor_id == investor_id).offset(skip).limit(limit).all()

    @classmethod
    def get_all(cls, db, skip: int = 0, limit: int = 100):
        """Lista todos os consultores com paginação"""
        return db.query(cls).offset(skip).limit(limit).all()


