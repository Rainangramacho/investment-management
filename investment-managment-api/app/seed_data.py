"""
Script para popular o banco de dados com dados mockados
Execute: python -m app.seed_data
"""
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import (
    User, Investor, Institution, Consultant, Project, Investment,
    Debit, ProjectActivity, ProjectPerson, ProjectResult
)
from app.auth import get_password_hash
from app.models import UserRole, ProjectStatus, InvestmentStatus
from datetime import datetime, timedelta
import os

# Criar tabelas
Base.metadata.create_all(bind=engine)

def seed_database():
    db: Session = SessionLocal()
    
    try:
        # Limpar dados existentes (opcional - comente se quiser manter dados existentes)
        print("Limpando dados existentes...")
        db.query(ProjectResult).delete()
        db.query(ProjectPerson).delete()
        db.query(ProjectActivity).delete()
        db.query(Debit).delete()
        db.query(Investment).delete()
        db.query(Project).delete()
        db.query(Consultant).delete()
        db.query(Investor).delete()
        db.query(Institution).delete()
        db.query(User).delete()
        db.commit()
        
        print("Criando usuários e perfis...")
        
        # Criar Investidores
        investor1_user = User(
            email="investidor1@email.com",
            hashed_password=get_password_hash("senha123"),
            full_name="João Silva",
            role=UserRole.INVESTOR,
            is_active=True
        )
        db.add(investor1_user)
        db.flush()
        
        investor1 = Investor(
            user_id=investor1_user.id,
            cpf_cnpj="123.456.789-00",
            phone="(11) 98765-4321",
            address="Rua das Flores, 123, São Paulo - SP"
        )
        db.add(investor1)
        
        investor2_user = User(
            email="investidor2@email.com",
            hashed_password=get_password_hash("senha123"),
            full_name="Maria Santos",
            role=UserRole.INVESTOR,
            is_active=True
        )
        db.add(investor2_user)
        db.flush()
        
        investor2 = Investor(
            user_id=investor2_user.id,
            cpf_cnpj="987.654.321-00",
            phone="(21) 91234-5678",
            address="Av. Atlântica, 456, Rio de Janeiro - RJ"
        )
        db.add(investor2)
        
        # Criar Instituições
        institution1_user = User(
            email="instituicao1@email.com",
            hashed_password=get_password_hash("senha123"),
            full_name="ONG Esperança",
            role=UserRole.INSTITUTION,
            is_active=True
        )
        db.add(institution1_user)
        db.flush()
        
        institution1 = Institution(
            user_id=institution1_user.id,
            cnpj="12.345.678/0001-90",
            phone="(11) 3456-7890",
            address="Rua da Solidariedade, 789, São Paulo - SP",
            description="Organização não governamental focada em educação e desenvolvimento social"
        )
        db.add(institution1)
        
        institution2_user = User(
            email="instituicao2@email.com",
            hashed_password=get_password_hash("senha123"),
            full_name="Fundação Verde",
            role=UserRole.INSTITUTION,
            is_active=True
        )
        db.add(institution2_user)
        db.flush()
        
        institution2 = Institution(
            user_id=institution2_user.id,
            cnpj="98.765.432/0001-10",
            phone="(21) 2345-6789",
            address="Av. Sustentável, 321, Rio de Janeiro - RJ",
            description="Fundação dedicada à preservação ambiental e sustentabilidade"
        )
        db.add(institution2)
        
        # Criar Admin
        admin_user = User(
            email="admin@email.com",
            hashed_password=get_password_hash("admin123"),
            full_name="Administrador",
            role=UserRole.ADMIN,
            is_active=True
        )
        db.add(admin_user)
        
        db.commit()
        print("✓ Usuários criados")
        
        # Criar Consultor (gerenciado pelo investidor1)
        print("Criando consultor...")
        consultant_user = User(
            email="consultor1@email.com",
            hashed_password=get_password_hash("senha123"),
            full_name="Carlos Consultor",
            role=UserRole.CONSULTANT,
            is_active=True
        )
        db.add(consultant_user)
        db.flush()
        
        consultant = Consultant(
            user_id=consultant_user.id,
            investor_id=investor1.id,
            phone="(11) 98765-9999",
            specialty="Análise de Investimentos e Relatórios Financeiros"
        )
        db.add(consultant)
        
        db.commit()
        print("✓ Consultor criado")
        
        # Criar Projetos
        print("Criando projetos...")
        
        project1 = Project(
            institution_id=institution1.id,
            name="Educação para Todos",
            description="Projeto voltado para oferecer educação de qualidade para crianças e jovens de comunidades carentes. Inclui aulas de reforço, atividades extracurriculares e apoio psicopedagógico.",
            status=ProjectStatus.IN_PROGRESS,
            budget=50000.00,
            start_date=datetime.now() - timedelta(days=60),
            end_date=datetime.now() + timedelta(days=120)
        )
        db.add(project1)
        
        project2 = Project(
            institution_id=institution1.id,
            name="Alimentação Saudável",
            description="Distribuição de alimentos nutritivos e oficinas de culinária para famílias em situação de vulnerabilidade social.",
            status=ProjectStatus.IN_PROGRESS,
            budget=30000.00,
            start_date=datetime.now() - timedelta(days=30),
            end_date=datetime.now() + timedelta(days=90)
        )
        db.add(project2)
        
        project3 = Project(
            institution_id=institution2.id,
            name="Reflorestamento Urbano",
            description="Plantio de árvores nativas em áreas urbanas degradadas, promovendo a recuperação ambiental e melhor qualidade de vida.",
            status=ProjectStatus.PLANNING,
            budget=75000.00,
            start_date=datetime.now() + timedelta(days=15),
            end_date=datetime.now() + timedelta(days=180)
        )
        db.add(project3)
        
        project4 = Project(
            institution_id=institution2.id,
            name="Energia Solar Comunitária",
            description="Instalação de painéis solares em comunidades de baixa renda, reduzindo custos de energia e promovendo sustentabilidade.",
            status=ProjectStatus.COMPLETED,
            budget=100000.00,
            start_date=datetime.now() - timedelta(days=180),
            end_date=datetime.now() - timedelta(days=30)
        )
        db.add(project4)
        
        db.commit()
        print("✓ Projetos criados")
        
        # Criar Investimentos
        print("Criando investimentos...")
        
        investment1 = Investment(
            investor_id=investor1.id,
            project_id=project1.id,
            amount=15000.00,
            status=InvestmentStatus.APPROVED,
            investment_date=datetime.now() - timedelta(days=50),
            notes="Investimento inicial para o projeto de educação"
        )
        db.add(investment1)
        
        investment2 = Investment(
            investor_id=investor1.id,
            project_id=project2.id,
            amount=10000.00,
            status=InvestmentStatus.APPROVED,
            investment_date=datetime.now() - timedelta(days=25),
            notes="Apoio ao projeto de alimentação"
        )
        db.add(investment2)
        
        investment3 = Investment(
            investor_id=investor2.id,
            project_id=project1.id,
            amount=20000.00,
            status=InvestmentStatus.APPROVED,
            investment_date=datetime.now() - timedelta(days=40),
            notes="Investimento significativo para educação"
        )
        db.add(investment3)
        
        investment4 = Investment(
            investor_id=investor2.id,
            project_id=project3.id,
            amount=25000.00,
            status=InvestmentStatus.APPROVED,
            investment_date=datetime.now() - timedelta(days=10),
            notes="Apoio ao reflorestamento"
        )
        db.add(investment4)
        
        investment5 = Investment(
            investor_id=investor1.id,
            project_id=project4.id,
            amount=30000.00,
            status=InvestmentStatus.COMPLETED,
            investment_date=datetime.now() - timedelta(days=150),
            notes="Investimento em energia solar"
        )
        db.add(investment5)
        
        db.commit()
        print("✓ Investimentos criados")
        
        # Criar Débitos (mock - sem arquivos reais)
        print("Criando débitos...")
        
        debit1 = Debit(
            investment_id=investment1.id,
            amount=5000.00,
            description="Material didático e livros",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=45)
        )
        db.add(debit1)
        
        debit2 = Debit(
            investment_id=investment1.id,
            amount=3000.00,
            description="Equipamentos de informática",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=30)
        )
        db.add(debit2)
        
        debit3 = Debit(
            investment_id=investment3.id,
            amount=8000.00,
            description="Mobiliário e estrutura física",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=35)
        )
        db.add(debit3)
        
        debit4 = Debit(
            investment_id=investment2.id,
            amount=5000.00,
            description="Alimentos e ingredientes",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=20)
        )
        db.add(debit4)
        
        debit5 = Debit(
            investment_id=investment5.id,
            amount=15000.00,
            description="Painéis solares e equipamentos",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=140)
        )
        db.add(debit5)
        
        debit6 = Debit(
            investment_id=investment2.id,
            amount=4000.00,
            description="Utensílios de cozinha e equipamentos",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=10)
        )
        db.add(debit6)
        
        debit7 = Debit(
            investment_id=investment3.id,
            amount=6000.00,
            description="Mudas de árvores e sementes",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=25)
        )
        db.add(debit7)
        
        debit8 = Debit(
            investment_id=investment4.id,
            amount=12000.00,
            description="Equipamentos de plantio e manutenção",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=5)
        )
        db.add(debit8)
        
        debit9 = Debit(
            investment_id=investment1.id,
            amount=2000.00,
            description="Material de escritório e administrativo",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=15)
        )
        db.add(debit9)
        
        debit10 = Debit(
            investment_id=investment4.id,
            amount=8000.00,
            description="Ferramentas e equipamentos de jardinagem",
            invoice_file_path=None,
            debit_date=datetime.now() - timedelta(days=2)
        )
        db.add(debit10)
        
        db.commit()
        print("✓ Débitos criados")
        
        # Criar Atividades dos Projetos
        print("Criando atividades dos projetos...")
        
        activity1 = ProjectActivity(
            project_id=project1.id,
            title="Início das aulas de reforço",
            description="Iniciadas as aulas de reforço escolar para 50 crianças da comunidade",
            activity_date=datetime.now() - timedelta(days=55)
        )
        db.add(activity1)
        
        activity2 = ProjectActivity(
            project_id=project1.id,
            title="Oficina de leitura",
            description="Realizada oficina de leitura com 30 participantes",
            activity_date=datetime.now() - timedelta(days=40)
        )
        db.add(activity2)
        
        activity3 = ProjectActivity(
            project_id=project2.id,
            title="Primeira distribuição de alimentos",
            description="Distribuídos 200 cestas básicas para famílias cadastradas",
            activity_date=datetime.now() - timedelta(days=25)
        )
        db.add(activity3)
        
        activity4 = ProjectActivity(
            project_id=project2.id,
            title="Oficina de culinária",
            description="Realizada primeira oficina de culinária saudável com 25 participantes",
            activity_date=datetime.now() - timedelta(days=15)
        )
        db.add(activity4)
        
        activity5 = ProjectActivity(
            project_id=project4.id,
            title="Instalação dos painéis solares",
            description="Concluída instalação de 20 painéis solares na comunidade",
            activity_date=datetime.now() - timedelta(days=120)
        )
        db.add(activity5)
        
        db.commit()
        print("✓ Atividades criadas")
        
        # Criar Pessoas dos Projetos
        print("Criando pessoas dos projetos...")
        
        person1 = ProjectPerson(
            project_id=project1.id,
            name="Ana Paula Costa",
            role="Coordenadora Pedagógica",
            email="ana.costa@ongesperanca.org",
            phone="(11) 98765-1234"
        )
        db.add(person1)
        
        person2 = ProjectPerson(
            project_id=project1.id,
            name="Carlos Mendes",
            role="Professor de Matemática",
            email="carlos.mendes@ongesperanca.org",
            phone="(11) 98765-2345"
        )
        db.add(person2)
        
        person3 = ProjectPerson(
            project_id=project2.id,
            name="Juliana Alves",
            role="Nutricionista",
            email="juliana.alves@ongesperanca.org",
            phone="(11) 98765-3456"
        )
        db.add(person3)
        
        person4 = ProjectPerson(
            project_id=project3.id,
            name="Roberto Silva",
            role="Engenheiro Ambiental",
            email="roberto.silva@fundacaoverde.org",
            phone="(21) 98765-4567"
        )
        db.add(person4)
        
        person5 = ProjectPerson(
            project_id=project4.id,
            name="Fernanda Lima",
            role="Coordenadora de Projetos",
            email="fernanda.lima@fundacaoverde.org",
            phone="(21) 98765-5678"
        )
        db.add(person5)
        
        db.commit()
        print("✓ Pessoas criadas")
        
        # Criar Resultados dos Projetos
        print("Criando resultados dos projetos...")
        
        result1 = ProjectResult(
            project_id=project1.id,
            title="Melhoria no desempenho escolar",
            description="Aumento de 40% na média de notas dos alunos participantes",
            metric_value=40,
            metric_unit="%"
        )
        db.add(result1)
        
        result2 = ProjectResult(
            project_id=project1.id,
            title="Alunos atendidos",
            description="Total de alunos beneficiados pelo projeto",
            metric_value=50,
            metric_unit="alunos"
        )
        db.add(result2)
        
        result3 = ProjectResult(
            project_id=project2.id,
            title="Famílias atendidas",
            description="Número de famílias que receberam cestas básicas",
            metric_value=200,
            metric_unit="famílias"
        )
        db.add(result3)
        
        result4 = ProjectResult(
            project_id=project4.id,
            title="Energia gerada",
            description="Energia solar gerada pelos painéis instalados",
            metric_value=5000,
            metric_unit="kWh/mês"
        )
        db.add(result4)
        
        result5 = ProjectResult(
            project_id=project4.id,
            title="Redução de custos",
            description="Redução nos custos de energia elétrica da comunidade",
            metric_value=60,
            metric_unit="%"
        )
        db.add(result5)
        
        db.commit()
        print("✓ Resultados criados")
        
        print("\n" + "="*50)
        print("DADOS MOCKADOS CRIADOS COM SUCESSO!")
        print("="*50)
        print("\n📋 DADOS DE LOGIN:")
        print("\n👤 INVESTIDORES:")
        print("  Email: investidor1@email.com | Senha: senha123")
        print("  Email: investidor2@email.com | Senha: senha123")
        print("\n🏢 INSTITUIÇÕES:")
        print("  Email: instituicao1@email.com | Senha: senha123")
        print("  Email: instituicao2@email.com | Senha: senha123")
        print("\n👨‍💼 ADMIN:")
        print("  Email: admin@email.com | Senha: admin123")
        print("\n📊 CONSULTOR:")
        print("  Email: consultor1@email.com | Senha: senha123")
        print("\n" + "="*50)
        
    except Exception as e:
        db.rollback()
        print(f"Erro ao criar dados mockados: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()




