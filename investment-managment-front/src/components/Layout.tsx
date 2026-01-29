import { Outlet, Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import './Layout.css'

const Layout = () => {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  // Determinar a classe CSS baseada no role do usuário
  const getNavbarClass = () => {
    if (!user) return 'navbar'
    const role = user.role.toLowerCase()
    // Investidor mantém a cor padrão (cinza)
    if (role === 'institution') return 'navbar navbar-institution'
    if (role === 'admin') return 'navbar navbar-admin'
    if (role === 'consultant') return 'navbar navbar-consultant'
    return 'navbar' // Cor padrão cinza para investidor e outros
  }

  return (
    <div className="layout">
      <nav className={getNavbarClass()}>
        <div className="nav-container">
          {/* <Link to="/" className="nav-logo">
            Gerenciador de Investimentos
          </Link> */}
          <div className="nav-menu">
            <Link to="/" className="nav-link">Home</Link>
            <Link to="/projects" className="nav-link">Projetos</Link>
            <Link to="/investments" className="nav-link">Investimentos</Link>
            <Link to="/invoices" className="nav-link">Notas Fiscais</Link>
            <Link to="/dashboard" className="nav-link">Dashboard</Link>
            <Link to="/reports" className="nav-link">Relatórios</Link>
            <div className="nav-user">
              <div className="user-info">
                <span className="user-name">{user?.full_name}</span>
                {user && (
                  <span className="user-badge">
                    {user.role === 'investor' && '👤 Investidor'}
                    {user.role === 'institution' && '🏢 Instituição'}
                    {user.role === 'admin' && '👨‍💼 Admin'}
                    {user.role === 'consultant' && '📊 Consultor'}
                  </span>
                )}
              </div>
              <button onClick={handleLogout} className="logout-btn">
                Sair
              </button>
            </div>
          </div>
        </div>
      </nav>
      <main className="main-content">
        <Outlet />
      </main>
    </div>
  )
}

export default Layout

