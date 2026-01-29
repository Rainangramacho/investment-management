import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from 'react-query'
import { Link } from 'react-router-dom'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './Invoices.css'
import '../styles/back-arrow.css'

interface Invoice {
  id: number
  invoice_number: string
  amount: number
  description: string | null
  invoice_date: string
  investment: {
    id: number
    project: {
      name: string
    }
  }
}

interface Investment {
  id: number
  project: {
    id: number
    name: string
  }
}

const Invoices = () => {
  const [showUpload, setShowUpload] = useState(false)
  const [uploadData, setUploadData] = useState({
    investment_id: '',
    invoice_number: '',
    amount: '',
    description: '',
    file: null as File | null,
  })
  const queryClient = useQueryClient()

  const { data: invoices, isLoading, error: invoicesError } = useQuery<Invoice[]>(
    'invoices',
    async () => {
      try {
        const response = await api.get('/api/invoices/')
        return response.data
      } catch (err: any) {
        console.error('Erro ao buscar notas fiscais:', err)
        throw err
      }
    },
    {
      retry: 1,
      onError: (err: any) => {
        console.error('Erro na query de notas fiscais:', err)
      }
    }
  )

  const { data: investments } = useQuery<Investment[]>(
    'investments',
    async () => {
      const response = await api.get('/api/investments/')
      return response.data
    },
    { enabled: showUpload }
  )

  const uploadMutation = useMutation(
    async (formData: FormData) => {
      const response = await api.post('/api/invoices', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      return response.data
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries('invoices')
        queryClient.invalidateQueries('investments')
        setShowUpload(false)
        setUploadData({
          investment_id: '',
          invoice_number: '',
          amount: '',
          description: '',
          file: null,
        })
      },
      onError: (error: any) => {
        const errorMessage = error.response?.data?.detail || 'Erro ao enviar nota fiscal'
        alert(errorMessage)
      },
    }
  )

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setUploadData({ ...uploadData, file: e.target.files[0] })
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    // Validações
    if (!uploadData.file) {
      alert('Selecione um arquivo')
      return
    }
    
    if (!uploadData.investment_id || uploadData.investment_id === '') {
      alert('Selecione um investimento')
      return
    }
    
    if (!uploadData.invoice_number || !uploadData.invoice_number.trim()) {
      alert('Número da nota fiscal é obrigatório')
      return
    }
    
    const amount = parseFloat(uploadData.amount)
    if (isNaN(amount) || amount <= 0) {
      alert('Valor deve ser um número maior que zero')
      return
    }

    const formData = new FormData()
    formData.append('investment_id', uploadData.investment_id)
    formData.append('invoice_number', uploadData.invoice_number.trim())
    formData.append('amount', amount.toString())
    if (uploadData.description && uploadData.description.trim()) {
      formData.append('description', uploadData.description.trim())
    }
    formData.append('file', uploadData.file)

    uploadMutation.mutate(formData)
  }

  const totalInvoices = invoices?.reduce((sum, inv) => sum + inv.amount, 0) || 0

  if (isLoading) {
    return (
      <div className="invoices">
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando...</div>
      </div>
    )
  }

  if (invoicesError) {
    return (
      <div className="invoices">
        <Link to="/" className="back-arrow">
          ←
        </Link>
        <div className="error-state">
          <p>Erro ao carregar notas fiscais</p>
          <p style={{ fontSize: '0.875rem', color: '#7f8c8d' }}>
            {invoicesError instanceof Error ? invoicesError.message : 'Tente recarregar a página'}
          </p>
        </div>
      </div>
    )
  }

  return (
    <div className="invoices">
      <Link to="/" className="back-arrow">
        ←
      </Link>
      <div className="invoices-header">
        <h1>Notas Fiscais</h1>
        <button onClick={() => setShowUpload(!showUpload)} className="btn-primary">
          {showUpload ? 'Cancelar' : 'Enviar Nota Fiscal'}
        </button>
      </div>

      {showUpload && (
        <div className="upload-form-card">
          <h2>Enviar Nova Nota Fiscal</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="investment_id">Investimento</label>
              <select
                id="investment_id"
                value={uploadData.investment_id}
                onChange={(e) => setUploadData({ ...uploadData, investment_id: e.target.value })}
                required
              >
                <option value="">Selecione um investimento</option>
                {investments?.map((inv) => (
                  <option key={inv.id} value={inv.id}>
                    {inv.project.name} - Investimento #{inv.id}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="invoice_number">Número da Nota Fiscal</label>
              <input
                type="text"
                id="invoice_number"
                value={uploadData.invoice_number}
                onChange={(e) => setUploadData({ ...uploadData, invoice_number: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="amount">Valor (R$)</label>
              <input
                type="number"
                id="amount"
                step="0.01"
                min="0"
                value={uploadData.amount}
                onChange={(e) => setUploadData({ ...uploadData, amount: e.target.value })}
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="description">Descrição</label>
              <textarea
                id="description"
                value={uploadData.description}
                onChange={(e) => setUploadData({ ...uploadData, description: e.target.value })}
                rows={3}
              />
            </div>

            <div className="form-group">
              <label htmlFor="file">Arquivo</label>
              <input
                type="file"
                id="file"
                accept=".pdf,.jpg,.jpeg,.png"
                onChange={handleFileChange}
                required
              />
            </div>

            <button type="submit" disabled={uploadMutation.isLoading} className="btn-primary">
              {uploadMutation.isLoading ? 'Enviando...' : 'Enviar'}
            </button>
          </form>
        </div>
      )}

      <div className="invoices-summary">
        <div className="summary-card">
          <h2>Total em Notas Fiscais</h2>
          <p className="summary-value">
            R$ {totalInvoices.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
          </p>
        </div>
        <div className="summary-card">
          <h2>Total de Notas</h2>
          <p className="summary-value">{invoices?.length || 0}</p>
        </div>
      </div>

      <div className="invoices-list">
        {invoices?.map((invoice) => (
          <div key={invoice.id} className="invoice-card">
            <div className="invoice-header">
              <h2>NF #{invoice.invoice_number}</h2>
              <span className="invoice-project">
                {invoice.investment?.project?.name || `Projeto #${invoice.investment_id}`}
              </span>
            </div>
            <div className="invoice-details">
              <div>
                <label>Valor</label>
                <p className="invoice-amount">
                  R$ {invoice.amount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
              <div>
                <label>Data</label>
                <p>
                  {format(new Date(invoice.invoice_date), "dd/MM/yyyy", { locale: ptBR })}
                </p>
              </div>
            </div>
            {invoice.description && (
              <div className="invoice-description">
                <label>Descrição</label>
                <p>{invoice.description}</p>
              </div>
            )}
          </div>
        ))}
      </div>

      {invoices?.length === 0 && (
        <div className="empty-state">
          <p>Nenhuma nota fiscal encontrada</p>
        </div>
      )}
    </div>
  )
}

export default Invoices



