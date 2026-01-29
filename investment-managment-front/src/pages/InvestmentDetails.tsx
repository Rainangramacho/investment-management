import { useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from 'react-query'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './InvestmentDetails.css'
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

interface Debit {
  id: number
  amount: number
  description: string
  debit_date: string
  invoice_file_path: string | null
  created_at: string
}

const InvestmentDetails = () => {
  const { id } = useParams<{ id: string }>()
  const { user } = useAuth()
  const queryClient = useQueryClient()
  
  const [showEditForm, setShowEditForm] = useState(false)
  const [showDebitForm, setShowDebitForm] = useState(false)
  const [debitSearch, setDebitSearch] = useState('')
  const [debitPage, setDebitPage] = useState(0)
  
  const [editData, setEditData] = useState({
    amount: '',
    status: '',
    notes: '',
  })
  
  const [debitData, setDebitData] = useState({
    amount: '',
    description: '',
    invoice_file: null as File | null,
  })

  const { data: investment, isLoading } = useQuery<Investment>(
    ['investment', id],
    async () => {
      const response = await api.get(`/api/investments/${id}`)
      return response.data
    },
    { enabled: !!id }
  )

  const DEBITS_PER_PAGE = 3

  // Buscar débitos com paginação e busca
  const { data: debitsData, isLoading: debitsLoading } = useQuery<{ debits: Debit[], total: number, total_amount: number }>(
    ['debits', id, debitPage, debitSearch],
    async () => {
      const params = new URLSearchParams()
      params.append('skip', (debitPage * DEBITS_PER_PAGE).toString())
      params.append('limit', DEBITS_PER_PAGE.toString())
      if (debitSearch) {
        params.append('description', debitSearch)
      }
      const response = await api.get(`/api/debits/investment/${id}?${params.toString()}`)
      // A resposta pode ser um array direto ou um objeto com paginação
      if (Array.isArray(response.data)) {
        const totalAmount = response.data.reduce((sum: number, debit: any) => sum + (debit.amount || 0), 0)
        return { debits: response.data, total: response.data.length, total_amount: totalAmount }
      }
      return response.data
    },
    { enabled: !!id }
  )

  const debits = debitsData?.debits || debitsData || []
  const debitsArray = Array.isArray(debits) ? debits : []

  // Calcular total de débitos usando o total_amount retornado pela API (independente da paginação)
  const totalDebits = debitsData?.total_amount || 0
  const netAmount = (investment?.amount || 0) - totalDebits

  // Verificar se o usuário pode editar
  const canEdit = user?.role === 'admin' || (user?.role === 'investor' && investment)
  const canCreateDebit = user?.role === 'admin' || (user?.role === 'investor' && investment)

  // Mutation para atualizar investimento
  const updateInvestmentMutation = useMutation(
    async (data: { amount?: number; status?: string; notes?: string }) => {
      const response = await api.patch(`/api/investments/${id}`, data)
      return response.data
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['investment', id])
        queryClient.invalidateQueries('investments')
        setShowEditForm(false)
        setEditData({ amount: '', status: '', notes: '' })
      },
    }
  )

  // Mutation para criar débito
  const createDebitMutation = useMutation(
    async (formData: FormData) => {
      const response = await api.post('/api/debits/', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      return response.data
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['debits', id])
        queryClient.invalidateQueries('investments')
        setShowDebitForm(false)
        setDebitData({ amount: '', description: '', invoice_file: null })
      },
    }
  )

  // Mutation para deletar débito
  const deleteDebitMutation = useMutation(
    async (debitId: number) => {
      await api.delete(`/api/debits/${debitId}`)
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['debits', id])
        queryClient.invalidateQueries('investments')
      },
    }
  )

  const handleEditClick = () => {
    if (investment) {
      setEditData({
        amount: investment.amount.toString(),
        status: investment.status,
        notes: investment.notes || '',
      })
      setShowEditForm(true)
    }
  }

  const handleEditSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    const updatePayload: any = {}
    
    if (editData.amount && parseFloat(editData.amount) !== investment?.amount) {
      updatePayload.amount = parseFloat(editData.amount)
    }
    if (editData.status && editData.status !== investment?.status) {
      updatePayload.status = editData.status
    }
    if (editData.notes !== (investment?.notes || '')) {
      updatePayload.notes = editData.notes || null
    }

    if (Object.keys(updatePayload).length > 0) {
      updateInvestmentMutation.mutate(updatePayload)
    } else {
      setShowEditForm(false)
    }
  }

  const handleDebitSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    const formData = new FormData()
    formData.append('investment_id', id!)
    formData.append('amount', debitData.amount)
    formData.append('description', debitData.description)
    if (debitData.invoice_file) {
      formData.append('invoice_file', debitData.invoice_file)
    }
    createDebitMutation.mutate(formData)
  }

  const handleDeleteDebit = (debitId: number) => {
    if (window.confirm('Tem certeza que deseja deletar este débito?')) {
      deleteDebitMutation.mutate(debitId)
    }
  }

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

  if (isLoading) {
    return (
      <div className="investment-details">
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando...</div>
      </div>
    )
  }

  if (!investment) {
    return (
      <div className="investment-details">
        <Link to="/investments" className="back-arrow">←</Link>
        <h1>Investimento não encontrado</h1>
      </div>
    )
  }

  return (
    <div className="investment-details">
      <Link to="/investments" className="back-arrow">←</Link>
      
      <div className="investment-header">
        <div>
          <h1>{investment.project?.name || `Projeto #${investment.project?.id ?? id}`}</h1>
          <span className={`status-badge ${getStatusClass(investment.status)}`}>
            {getStatusLabel(investment.status)}
          </span>
        </div>
        {canEdit && (
          <button onClick={handleEditClick} className="btn-primary">
            Editar Investimento
          </button>
        )}
      </div>

      {showEditForm && (
        <div className="edit-form-container">
          <h2>Editar Investimento</h2>
          <form onSubmit={handleEditSubmit}>
            <div className="form-group">
              <label htmlFor="amount">Valor (R$)</label>
              <input
                type="number"
                id="amount"
                value={editData.amount}
                onChange={(e) => setEditData({ ...editData, amount: e.target.value })}
                step="0.01"
                min="0.01"
                required
              />
            </div>
            
            <div className="form-group">
              <label htmlFor="status">Status</label>
              <select
                id="status"
                value={editData.status}
                onChange={(e) => setEditData({ ...editData, status: e.target.value })}
                required
              >
                <option value="pending">Pendente</option>
                <option value="approved">Aprovado</option>
                <option value="rejected">Rejeitado</option>
                <option value="completed">Concluído</option>
              </select>
            </div>
            
            <div className="form-group">
              <label htmlFor="notes">Observações</label>
              <textarea
                id="notes"
                value={editData.notes}
                onChange={(e) => setEditData({ ...editData, notes: e.target.value })}
                rows={4}
              />
            </div>
            
            <div className="form-actions">
              <button
                type="button"
                onClick={() => setShowEditForm(false)}
                className="btn-secondary"
              >
                Cancelar
              </button>
              <button
                type="submit"
                disabled={updateInvestmentMutation.isLoading}
                className="btn-primary"
              >
                {updateInvestmentMutation.isLoading ? 'Salvando...' : 'Salvar'}
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="investment-info">
        <div className="info-card">
          <h3>Informações do Investimento</h3>
          <div className="info-grid">
            <div>
              <label>Valor Investido</label>
              <p className="info-value">
                R$ {investment.amount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div>
              <label>Total em Débitos</label>
              <p className="info-value" style={{ color: '#e74c3c' }}>
                - R$ {totalDebits.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div>
              <label>Valor Líquido</label>
              <p className="info-value" style={{ color: netAmount >= 0 ? '#27ae60' : '#e74c3c', fontWeight: 'bold' }}>
                R$ {netAmount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div>
              <label>Data do Investimento</label>
              <p>
                {format(new Date(investment.investment_date), "dd/MM/yyyy 'às' HH:mm", { locale: ptBR })}
              </p>
            </div>
            {investment.notes && (
              <div className="full-width">
                <label>Observações</label>
                <p>{investment.notes}</p>
              </div>
            )}
          </div>
        </div>
      </div>

      <div className="debits-section">
        <div className="debits-section-wrapper">
            <div className="section-header">
              <h2>Débitos</h2>
              {canCreateDebit && (
                <button onClick={() => setShowDebitForm(true)} className="btn-primary">
                  + Cadastrar Débito
                </button>
              )}
            </div>

            {showDebitForm && (
              <div className="debit-form-container">
                <h3>Cadastrar Novo Débito</h3>
                <form onSubmit={handleDebitSubmit}>
              <div className="form-group">
                <label htmlFor="debit-amount">Valor do Débito (R$)</label>
                <input
                  type="number"
                  id="debit-amount"
                  value={debitData.amount}
                  onChange={(e) => setDebitData({ ...debitData, amount: e.target.value })}
                  step="0.01"
                  min="0.01"
                  required
                />
              </div>
              
              <div className="form-group">
                <label htmlFor="debit-description">Descrição</label>
                <input
                  type="text"
                  id="debit-description"
                  value={debitData.description}
                  onChange={(e) => setDebitData({ ...debitData, description: e.target.value })}
                  required
                  placeholder="Ex: Taxa administrativa, Comissão, etc."
                />
              </div>
              
              <div className="form-group">
                <label htmlFor="invoice-file">Nota Fiscal (opcional)</label>
                <input
                  type="file"
                  id="invoice-file"
                  accept=".pdf,.jpg,.jpeg,.png,.doc,.docx"
                  onChange={(e) => setDebitData({ ...debitData, invoice_file: e.target.files?.[0] || null })}
                />
                <small>Formatos aceitos: PDF, JPG, PNG, DOC, DOCX</small>
              </div>
              
              <div className="form-actions">
                <button
                  type="button"
                  onClick={() => {
                    setShowDebitForm(false)
                    setDebitData({ amount: '', description: '', invoice_file: null })
                  }}
                  className="btn-secondary"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  disabled={createDebitMutation.isLoading}
                  className="btn-primary"
                >
                  {createDebitMutation.isLoading ? 'Cadastrando...' : 'Cadastrar Débito'}
                </button>
                </div>
              </form>
            </div>
            )}

            <div className="debits-search">
              <input
                type="text"
                placeholder="Buscar débitos por descrição..."
                value={debitSearch}
                onChange={(e) => {
                  setDebitSearch(e.target.value)
                  setDebitPage(0)
                }}
                className="search-input"
              />
            </div>

            {debitsLoading ? (
              <div style={{ textAlign: 'center', padding: '2rem' }}>Carregando débitos...</div>
            ) : debitsArray.length > 0 ? (
              <div className="debits-list-container">
                <ul className="debits-list">
                  <li className="debits-list-header">
                    <span className="col-descricao">Descrição</span>
                    <span className="col-data">Data</span>
                    <span className="col-valor">Valor</span>
                    <span className="col-acoes">Ações</span>
                  </li>
                  {debitsArray.map((debit) => (
                    <li key={debit.id} className="debit-row">
                      <span className="col-descricao">
                        <span className="debit-desc">{debit.description}</span>
                        {debit.invoice_file_path && (
                          <a
                            href={`http://localhost:8000/${debit.invoice_file_path}`}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="invoice-link-inline"
                          >
                            📄 Nota
                          </a>
                        )}
                      </span>
                      <span className="col-data">
                        {format(new Date(debit.debit_date), "dd/MM/yyyy", { locale: ptBR })}
                      </span>
                      <span className="col-valor debit-amount">
                        - R$ {debit.amount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                      </span>
                      <span className="col-acoes">
                        {canCreateDebit && (
                          <button
                            onClick={() => handleDeleteDebit(debit.id)}
                            className="btn-danger btn-danger-sm"
                          >
                            Deletar
                          </button>
                        )}
                      </span>
                    </li>
                  ))}
                </ul>
                {/* Paginação horizontal */}
                {debitsData && debitsData.total > DEBITS_PER_PAGE && (
                  <div className="pagination-horizontal">
                    <button
                      onClick={() => setDebitPage(Math.max(0, debitPage - 1))}
                      disabled={debitPage === 0}
                      className="pagination-btn"
                      aria-label="Página anterior"
                    >
                      ← Anterior
                    </button>
                    <div className="pagination-pages">
                      {Array.from({ length: Math.ceil(debitsData.total / DEBITS_PER_PAGE) }, (_, i) => (
                        <button
                          key={i}
                          onClick={() => setDebitPage(i)}
                          className={`pagination-page ${debitPage === i ? 'active' : ''}`}
                          aria-label={`Página ${i + 1}`}
                        >
                          {i + 1}
                        </button>
                      ))}
                    </div>
                    <button
                      onClick={() => setDebitPage(debitPage + 1)}
                      disabled={(debitPage + 1) * DEBITS_PER_PAGE >= debitsData.total}
                      className="pagination-btn"
                      aria-label="Próxima página"
                    >
                      Próxima →
                    </button>
                  </div>
                )}
                {(!debitsData || !debitsData.total) && debitsArray.length >= DEBITS_PER_PAGE && (
                  <div className="pagination-horizontal">
                    <button
                      onClick={() => setDebitPage(Math.max(0, debitPage - 1))}
                      disabled={debitPage === 0}
                      className="pagination-btn"
                    >
                      ← Anterior
                    </button>
                    <span className="pagination-info">Página {debitPage + 1}</span>
                    <button
                      onClick={() => setDebitPage(debitPage + 1)}
                      disabled={debitsArray.length < DEBITS_PER_PAGE}
                      className="pagination-btn"
                    >
                      Próxima →
                    </button>
                  </div>
                )}
              </div>
            ) : (
              <div className="empty-state">
                <p>Nenhum débito cadastrado</p>
              </div>
            )}
          </div>
        </div>
      </div>
  )
}

export default InvestmentDetails

