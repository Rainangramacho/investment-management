import { useAuth } from '../contexts/AuthContext'
import { Link } from 'react-router-dom'
import './Home.css'

const Home = () => {
  const { user, loading } = useAuth()

  if (loading) {
    return (
      <div className="home">
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando...</div>
      </div>
    )
  }

  return (
    <div className="home">
      <h1>Bem-vindo, {user?.full_name || 'Usuário'}!</h1>
      <p className="home-subtitle">Sistema de Gerenciamento de Investimentos</p>
      
      <div className="home-cards">
        <Link to="/projects" className="home-card">
          <h2>Projetos</h2>
          <p>Visualize e gerencie seus projetos</p>
        </Link>
        
        <Link to="/investments" className="home-card">
          <h2>Investimentos</h2>
          <p>Acompanhe seus investimentos</p>
        </Link>
        
        <Link to="/dashboard" className="home-card">
          <h2>Dashboard</h2>
          <p>Visualize métricas e indicadores</p>
        </Link>
        
        <Link to="/reports" className="home-card">
          <h2>Relatórios</h2>
          <p>Gere relatórios detalhados</p>
        </Link>
      </div>
    </div>
  )
}

export default Home

