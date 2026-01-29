import { useQuery } from 'react-query'
import { Link } from 'react-router-dom'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './Projects.css'
import '../styles/back-arrow.css'

interface Project {
  id: number
  name: string
  description: string
  status: string
  budget: number
  start_date: string | null
  end_date: string | null
  institution_id: number
  created_at: string
}

const Projects = () => {
  const { data: projects, isLoading, error } = useQuery<Project[]>(
    'projects',
    async () => {
      const response = await api.get('/api/projects')
      return response.data
    }
  )

  const getStatusLabel = (status: string) => {
    const labels: { [key: string]: string } = {
      planning: 'Planejamento',
      in_progress: 'Em Andamento',
      completed: 'Concluído',
      cancelled: 'Cancelado',
    }
    return labels[status] || status
  }

  const getStatusClass = (status: string) => {
    const classes: { [key: string]: string } = {
      planning: 'status-planning',
      in_progress: 'status-progress',
      completed: 'status-completed',
      cancelled: 'status-cancelled',
    }
    return classes[status] || ''
  }

  if (isLoading) return <div>Carregando...</div>
  if (error) return <div>Erro ao carregar projetos</div>

  return (
    <div className="projects">
      <Link to="/" className="back-arrow">
        ←
      </Link>
      <div className="projects-header">
        <h1>Projetos</h1>
        <Link to="/projects/new" className="btn-primary">
          Novo Projeto
        </Link>
      </div>

      <div className="projects-grid">
        {projects?.map((project) => (
          <Link key={project.id} to={`/projects/${project.id}`} className="project-card">
            <h2>{project.name}</h2>
            <p className="project-description">{project.description}</p>
            <div className="project-info">
              <span className={`status-badge ${getStatusClass(project.status)}`}>
                {getStatusLabel(project.status)}
              </span>
              <span className="project-budget">
                R$ {project.budget.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </span>
            </div>
            {project.start_date && (
              <p className="project-date">
                Início: {format(new Date(project.start_date), "dd/MM/yyyy", { locale: ptBR })}
              </p>
            )}
          </Link>
        ))}
      </div>

      {projects?.length === 0 && (
        <div className="empty-state">
          <p>Nenhum projeto encontrado</p>
          <Link to="/projects/new" className="btn-primary">
            Criar Primeiro Projeto
          </Link>
        </div>
      )}
    </div>
  )
}

export default Projects

