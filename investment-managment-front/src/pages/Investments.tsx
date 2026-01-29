import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from 'react-query'
import { Link } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './Investments.css'
import '../styles/back-arrow.css'

interface Investment {
  id: number
  amount: number
  status: string
  investment_date: string
  notes: string | null
  project: {
    id: number
    name: string
  }
}

interface Project {
  id: number
  name: string
  description: string
  status: string
  budget: number
  institution_id: number
}

const Investments = () => {
  const { user, loading: authLoading } = useAuth()
  const queryClient = useQueryClient()
  const [showCreateForm, setShowCreateForm] = useState(false)
  const [formData, setFormData] = useState({
    project_id: '',
    amount: '',
    notes: '',
  })
  const [error, setError] = useState('')

  const { data: investments, isLoading, error: investmentsError } = useQuery<Investment[]>(
    'investments',
    async () => {
      try {
        const response = await api.get('/api/investments/')
        console.log('Investments response:', response.data)
        // Verificar se a resposta é um array
        if (!Array.isArray(response.data)) {
          console.error('Resposta não é um array:', response.data)
          return []
        }
        return response.data
      } catch (err: any) {
        console.error('Erro ao buscar investimentos:', err)
        console.error('Erro completo:', err.response?.data || err.message)
        throw err
      }
    },
    {
      retry: 1,
      onError: (err: any) => {
        console.error('Erro na query de investimentos:', err)
        console.error('Detalhes do erro:', err.response?.data || err.message)
      }
    }
  )

  const { data: projects } = useQuery<Project[]>(
    'projects',
    async () => {
      const response = await api.get('/api/projects')
      return response.data
    },
    { enabled: showCreateForm }
  )

  const createInvestmentMutation = useMutation(
    async (data: { project_id: number; amount: number; notes?: string }) => {
      const response = await api.post('/api/investments/', data)
      return response.data
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries('investments')
        queryClient.invalidateQueries('dashboard')
        setShowCreateForm(false)
        setFormData({ project_id: '', amount: '', notes: '' })
        setError('')
      },
      onError: (err: any) => {
        const errorMessage = err.response?.data?.detail || 'Erro ao criar investimento'
        setError(errorMessage)
      },
    }
  )

  const getStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      pending: 'Pendente',
      approved: 'Aprovado',
      rejected: 'Rejeitado',
      completed: 'Concluído',
    }
    return labels[status] || status
  }

  const getStatusClass = (status: string) => {
    const classes: { [key: string]: string } = {
      pending: 'status-pending',
      approved: 'status-approved',
      rejected: 'status-rejected',
      completed: 'status-completed',
    }
    return classes[status] || ''
  }

  const getProjectStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      planning: 'Planejamento',
      in_progress: 'Em Andamento',
      completed: 'Concluído',
      cancelled: 'Cancelado',
    }
    return labels[status] || status
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    })
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')

    if (!formData.project_id || formData.project_id === '') {
      setError('Selecione um projeto')
      return
    }

    const amount = parseFloat(formData.amount)
    if (isNaN(amount) || amount <= 0) {
      setError('Valor deve ser um número maior que zero')
      return
    }

    createInvestmentMutation.mutate({
      project_id: parseInt(formData.project_id),
      amount: amount,
      notes: formData.notes.trim() || undefined,
    })
  }

  // Calcular total investido de forma segura
  const totalInvested = Array.isArray(investments) 
    ? investments.reduce((sum, inv) => sum + (inv?.amount || 0), 0) 
    : 0

  if (authLoading) {
    return (
      <div className="investments">
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando...</div>
      </div>
    )
  }

  if (isLoading) {
    return (
      <div className="investments">
        <h1>Investimentos</h1>
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando investimentos...</div>
      </div>
    )
  }
  
  if (investmentsError) {
    const errorMessage = investmentsError instanceof Error 
      ? investmentsError.message 
      : (investmentsError as any)?.response?.data?.detail || 'Erro ao carregar investimentos'
    
    return (
      <div className="investments">
        <h1>Investimentos</h1>
        <div className="error-state">
          <p>Erro ao carregar investimentos</p>
          <p style={{ fontSize: '0.875rem', color: '#7f8c8d' }}>
            {errorMessage}
          </p>
        </div>
      </div>
    )
  }

  const isInvestor = user?.role === 'investor'
  const investmentsList = Array.isArray(investments) ? investments : []

  return (
    <div className="investments">
      <Link to="/" className="back-arrow">
        ←
      </Link>
      <div className="investments-header">
        <h1>Investimentos</h1>
        {isInvestor && (
          <button onClick={() => setShowCreateForm(!showCreateForm)} className="btn-primary">
            {showCreateForm ? 'Cancelar' : 'Novo Investimento'}
          </button>
        )}
      </div>

      {showCreateForm && isInvestor && (
        <div className="create-investment-form">
          <h2>Criar Novo Investimento</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="project_id">Projeto</label>
              <select
                id="project_id"
                name="project_id"
                value={formData.project_id}
                onChange={handleChange}
                required
              >
                <option value="">Selecione um projeto</option>
                {projects?.map((project) => {
                  const budgetFormatted = project.budget.toLocaleString('pt-BR', { minimumFractionDigits: 2 })
                  const statusLabel = getProjectStatusLabel(project.status)
                  return (
                    <option key={project.id} value={project.id}>
                      {project.name} - {statusLabel} (R$ {budgetFormatted})
                    </option>
                  )
                })}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="amount">Valor do Investimento (R$)</label>
              <input
                type="number"
                id="amount"
                name="amount"
                value={formData.amount}
                onChange={handleChange}
                step="0.01"
                min="0.01"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="notes">Observações (opcional)</label>
              <textarea
                id="notes"
                name="notes"
                value={formData.notes}
                onChange={handleChange}
                rows={4}
                placeholder="Adicione observações sobre este investimento..."
              />
            </div>

            {error && <div className="error-message">{error}</div>}

            <div className="form-actions">
              <button
                type="button"
                onClick={() => {
                  setShowCreateForm(false)
                  setFormData({ project_id: '', amount: '', notes: '' })
                  setError('')
                }}
                className="btn-secondary"
              >
                Cancelar
              </button>
              <button
                type="submit"
                disabled={createInvestmentMutation.isLoading}
                className="btn-primary"
              >
                {createInvestmentMutation.isLoading ? 'Criando...' : 'Criar Investimento'}
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="investments-summary">
        <div className="summary-card">
          <h2>Total Investido</h2>
          <p className="summary-value">
            R$ {totalInvested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
          </p>
        </div>
        <div className="summary-card">
          <h2>Total de Investimentos</h2>
          <p className="summary-value">{investmentsList.length}</p>
        </div>
      </div>

      <div className="investments-list">
        {investmentsList.map((investment) => (
          <Link 
            key={investment.id} 
            to={`/investments/${investment.id}`}
            className="investment-card"
            style={{ textDecoration: 'none', display: 'block' }}
          >
            <div className="investment-header">
              <h2>{investment.project?.name || `Projeto #${investment.project_id}`}</h2>
              <span className={`status-badge ${getStatusClass(investment.status)}`}>
                {getStatusLabel(investment.status)}
              </span>
            </div>
            <div className="investment-details">
              <div>
                <label>Valor</label>
                <p className="investment-amount">
                  R$ {investment.amount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
              <div>
                <label>Data</label>
                <p>
                  {format(new Date(investment.investment_date), "dd/MM/yyyy", { locale: ptBR })}
                </p>
              </div>
            </div>
            {investment.notes && (
              <div className="investment-notes">
                <label>Observações</label>
                <p>{investment.notes}</p>
              </div>
            )}
          </Link>
        ))}
      </div>

      {investmentsList.length === 0 && !isLoading && (
        <div className="empty-state">
          <p>Nenhum investimento encontrado</p>
          {isInvestor && (
            <button 
              onClick={() => setShowCreateForm(true)} 
              className="btn-primary"
              style={{ marginTop: '1rem' }}
            >
              Criar Primeiro Investimento
            </button>
          )}
        </div>
      )}
    </div>
  )
}

export default Investments

