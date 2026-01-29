import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useQuery } from 'react-query'
import api from '../services/api'
import './CreateProject.css'
import '../styles/back-arrow.css'

interface Institution {
  id: number
  cnpj: string
  user: {
    full_name: string
  }
}

const CreateProject = () => {
  const [formData, setFormData] = useState({
    institution_id: '',
    name: '',
    description: '',
    budget: '',
    start_date: '',
    end_date: '',
  })
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const { data: institutions } = useQuery<Institution[]>(
    'institutions',
    async () => {
      const response = await api.get('/api/institutions')
      return response.data
    }
  )

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    })
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    try {
      // Validações
      if (!formData.institution_id || formData.institution_id === '') {
        setError('Selecione uma instituição')
        setLoading(false)
        return
      }

      const institutionId = parseInt(formData.institution_id)
      if (isNaN(institutionId)) {
        setError('ID da instituição inválido')
        setLoading(false)
        return
      }

      const budget = parseFloat(formData.budget)
      if (isNaN(budget) || budget <= 0) {
        setError('Orçamento deve ser um valor válido maior que zero')
        setLoading(false)
        return
      }

      if (!formData.name.trim()) {
        setError('Nome do projeto é obrigatório')
        setLoading(false)
        return
      }

      // Preparar dados do projeto
      const projectData: any = {
        institution_id: institutionId,
        name: formData.name.trim(),
        budget: budget,
      }

      // Adicionar descrição apenas se não estiver vazia
      if (formData.description && formData.description.trim()) {
        projectData.description = formData.description.trim()
      }

      // Converter datas do formato HTML (YYYY-MM-DD) para ISO datetime
      if (formData.start_date) {
        // Adiciona horário 00:00:00 para criar um datetime válido
        projectData.start_date = `${formData.start_date}T00:00:00`
      }
      if (formData.end_date) {
        // Adiciona horário 00:00:00 para criar um datetime válido
        projectData.end_date = `${formData.end_date}T00:00:00`
      }

      // Validar que data de término não seja anterior à data de início
      if (projectData.start_date && projectData.end_date) {
        if (new Date(projectData.end_date) < new Date(projectData.start_date)) {
          setError('Data de término não pode ser anterior à data de início')
          setLoading(false)
          return
        }
      }

      await api.post('/api/projects', projectData)
      navigate('/projects')
    } catch (err: any) {
      console.error('Erro ao criar projeto:', err.response?.data)
      let errorMessage = 'Erro ao criar projeto'
      
      if (err.response?.data) {
        if (Array.isArray(err.response.data.detail)) {
          errorMessage = err.response.data.detail.map((d: any) => d.msg || d).join(', ')
        } else {
          errorMessage = err.response.data.detail || err.response.data.message || errorMessage
        }
      }
      
      setError(errorMessage)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="create-project">
      <Link to="/projects" className="back-arrow">
        ←
      </Link>
      <h1>Criar Novo Projeto</h1>
      <form onSubmit={handleSubmit} className="project-form">
        <div className="form-group">
          <label htmlFor="institution_id">Instituição</label>
          <select
            id="institution_id"
            name="institution_id"
            value={formData.institution_id}
            onChange={handleChange}
            required
          >
            <option value="">Selecione uma instituição</option>
            {institutions?.map((inst) => (
              <option key={inst.id} value={inst.id}>
                {inst.user.full_name} - {inst.cnpj}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="name">Nome do Projeto</label>
          <input
            type="text"
            id="name"
            name="name"
            value={formData.name}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="description">Descrição</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={5}
          />
        </div>

        <div className="form-group">
          <label htmlFor="budget">Orçamento (R$)</label>
          <input
            type="number"
            id="budget"
            name="budget"
            value={formData.budget}
            onChange={handleChange}
            step="0.01"
            min="0"
            required
          />
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="start_date">Data de Início</label>
            <input
              type="date"
              id="start_date"
              name="start_date"
              value={formData.start_date}
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label htmlFor="end_date">Data de Término</label>
            <input
              type="date"
              id="end_date"
              name="end_date"
              value={formData.end_date}
              onChange={handleChange}
            />
          </div>
        </div>

        {error && <div className="error-message">{error}</div>}

        <div className="form-actions">
          <button type="button" onClick={() => navigate('/projects')} className="btn-secondary">
            Cancelar
          </button>
          <button type="submit" disabled={loading} className="btn-primary">
            {loading ? 'Criando...' : 'Criar Projeto'}
          </button>
        </div>
      </form>
    </div>
  )
}

export default CreateProject

