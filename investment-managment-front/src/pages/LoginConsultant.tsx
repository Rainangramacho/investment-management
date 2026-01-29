import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import './LoginConsultant.css'

const LoginConsultant = () => {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    try {
      await login(email, password)
      // Verificar se o usuário é realmente um consultor
      const token = localStorage.getItem('token')
      if (token) {
        const response = await fetch('http://localhost:8000/api/auth/me', {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })
        const user = await response.json()
        if (user.role !== 'consultant') {
          localStorage.removeItem('token')
          setError('Acesso negado. Esta área é exclusiva para consultores.')
          return
        }
      }
      navigate('/')
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Erro ao fazer login')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="login-consultant-container">
      <div className="login-consultant-card">
        <h1>Login Consultor</h1>
        <p className="consultant-subtitle">Área exclusiva para consultores</p>
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              type="email"
              id="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="form-group">
            <label htmlFor="password">Senha</label>
            <input
              type="password"
              id="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>
          {error && <div className="error-message">{error}</div>}
          <button type="submit" disabled={loading} className="submit-btn">
            {loading ? 'Entrando...' : 'Entrar'}
          </button>
        </form>
        <div className="register-links">
          <p>Não é um consultor?</p>
          <Link to="/login">Voltar ao login geral</Link>
        </div>
      </div>
    </div>
  )
}

export default LoginConsultant

