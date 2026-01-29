import { useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from 'react-query'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './ProjectDetails.css'
import '../styles/back-arrow.css'

const ProjectDetails = () => {
  const { id } = useParams<{ id: string }>()
  const { user } = useAuth()
  const queryClient = useQueryClient()

  const { data: project, isLoading } = useQuery(
    ['project', id],
    async () => {
      const response = await api.get(`/api/projects/${id}`)
      return response.data
    }
  )

  const { data: dashboard } = useQuery(
    ['dashboard', id],
    async () => {
      const response = await api.get(`/api/dashboards/projects/${id}`)
      return response.data
    },
    { enabled: !!id }
  )

  const { data: activities } = useQuery(
    ['activities', id],
    async () => {
      const response = await api.get(`/api/project-activities/project/${id}`)
      return response.data
    },
    { enabled: !!id }
  )

  const { data: people } = useQuery(
    ['people', id],
    async () => {
      const response = await api.get(`/api/project-people/project/${id}`)
      return response.data
    },
    { enabled: !!id }
  )

  const { data: results } = useQuery(
    ['results', id],
    async () => {
      const response = await api.get(`/api/project-results/project/${id}`)
      return response.data
    },
    { enabled: !!id }
  )

  // Mutation para atualizar status do projeto
  const updateStatusMutation = useMutation(
    async (newStatus: string) => {
      const response = await api.patch(`/api/projects/${id}`, { status: newStatus })
      return response.data
    },
    {
      onSuccess: () => {
        queryClient.invalidateQueries(['project', id])
        queryClient.invalidateQueries(['dashboard', id])
      },
    }
  )

  const handleStatusChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const newStatus = e.target.value
    if (newStatus && newStatus !== project?.status) {
      if (window.confirm(`Deseja alterar o status do projeto para "${getStatusLabel(newStatus)}"?`)) {
        updateStatusMutation.mutate(newStatus)
      } else {
        // Reset select to current status
        e.target.value = project?.status || ''
      }
    }
  }

  const getStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      planning: 'Planejamento',
      in_progress: 'Em Andamento',
      completed: 'Concluído',
      cancelled: 'Cancelado',
    }
    return labels[status] || status
  }

  // Verificar se o usuário pode editar o projeto (instituição dona ou admin)
  const canEditProject = user && (
    user.role === 'admin' || 
    user.role === 'institution'
  )

  if (isLoading) return <div>Carregando...</div>
  if (!project) return <div>Projeto não encontrado</div>

  return (
    <div className="project-details">
      <Link to="/projects" className="back-arrow">
        ←
      </Link>

      <div className="project-info-card">
        <h1 className="project-title">{project.name}</h1>
        <h3 className="section-subtitle">Informações do Projeto</h3>
        <div className="info-grid">
          <div>
            <label>Status</label>
            {canEditProject ? (
              <select
                value={project.status}
                onChange={handleStatusChange}
                disabled={updateStatusMutation.isLoading}
                className={`status-select status-${project.status}`}
              >
                <option value="planning">Planejamento</option>
                <option value="in_progress">Em Andamento</option>
                <option value="completed">Concluído</option>
                <option value="cancelled">Cancelado</option>
              </select>
            ) : (
              <p className={`status-badge status-${project.status}`}>
                {project.status === 'planning' && 'Planejamento'}
                {project.status === 'in_progress' && 'Em Andamento'}
                {project.status === 'completed' && 'Concluído'}
                {project.status === 'cancelled' && 'Cancelado'}
              </p>
            )}
          </div>
          <div>
            <label>Orçamento</label>
            <p>R$ {project.budget.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
          </div>
          {project.start_date && (
            <div>
              <label>Data de Início</label>
              <p>{format(new Date(project.start_date), "dd/MM/yyyy", { locale: ptBR })}</p>
            </div>
          )}
          {project.end_date && (
            <div>
              <label>Data de Término</label>
              <p>{format(new Date(project.end_date), "dd/MM/yyyy", { locale: ptBR })}</p>
            </div>
          )}
        </div>
        {project.description && (
          <div className="description">
            <label>Descrição</label>
            <p>{project.description}</p>
          </div>
        )}
      </div>

      {dashboard && (
        <div className="dashboard-summary">
          <h2>Resumo</h2>
          <div className="summary-grid">
            <div className="summary-card">
              <h3>Total Investido</h3>
              <p className="summary-value">
                R$ {dashboard.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h3>Total em Notas Fiscais</h3>
              <p className="summary-value">
                R$ {dashboard.total_invoices.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h3>Atividades</h3>
              <p className="summary-value">{dashboard.activities_count}</p>
            </div>
            <div className="summary-card">
              <h3>Pessoas Envolvidas</h3>
              <p className="summary-value">{dashboard.people_count}</p>
            </div>
            <div className="summary-card">
              <h3>Resultados</h3>
              <p className="summary-value">{dashboard.results_count}</p>
            </div>
          </div>
        </div>
      )}

      <div className="sections-grid">
        <div className="section-card">
          <h2>Atividades ({activities?.length || 0})</h2>
          <div className="activities-list">
            {activities?.map((activity: any) => (
              <div key={activity.id} className="activity-item">
                <h3>{activity.title}</h3>
                {activity.description && <p>{activity.description}</p>}
                <span className="activity-date">
                  {format(new Date(activity.activity_date), "dd/MM/yyyy", { locale: ptBR })}
                </span>
              </div>
            ))}
            {(!activities || activities.length === 0) && (
              <p className="empty-message">Nenhuma atividade registrada</p>
            )}
          </div>
        </div>

        <div className="section-card">
          <h2>Pessoas Envolvidas ({people?.length || 0})</h2>
          <div className="people-list">
            {people?.map((person: any) => (
              <div key={person.id} className="person-item">
                <h3>{person.name}</h3>
                {person.role && <p className="person-role">{person.role}</p>}
                {person.email && <p className="person-contact">{person.email}</p>}
                {person.phone && <p className="person-contact">{person.phone}</p>}
              </div>
            ))}
            {(!people || people.length === 0) && (
              <p className="empty-message">Nenhuma pessoa cadastrada</p>
            )}
          </div>
        </div>

        <div className="section-card">
          <h2>Resultados ({results?.length || 0})</h2>
          <div className="results-list">
            {results?.map((result: any) => (
              <div key={result.id} className="result-item">
                <h3>{result.title}</h3>
                {result.description && <p>{result.description}</p>}
                {result.metric_value && (
                  <p className="metric">
                    {result.metric_value} {result.metric_unit || ''}
                  </p>
                )}
                <span className="result-date">
                  {format(new Date(result.result_date), "dd/MM/yyyy", { locale: ptBR })}
                </span>
              </div>
            ))}
            {(!results || results.length === 0) && (
              <p className="empty-message">Nenhum resultado registrado</p>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default ProjectDetails

