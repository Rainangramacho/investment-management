import { useState } from 'react'
import { useQuery } from 'react-query'
import { Link } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import './Reports.css'
import '../styles/back-arrow.css'

const Reports = () => {
  const { user } = useAuth()
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')

  const { data: investorReport, isLoading: investorLoading } = useQuery(
    ['investor-report', startDate, endDate],
    async () => {
      const params = new URLSearchParams()
      if (startDate) params.append('start_date', startDate)
      if (endDate) params.append('end_date', endDate)
      const response = await api.get(`/api/reports/investor/summary?${params.toString()}`)
      return response.data
    },
    { enabled: user?.role === 'investor' }
  )

  const { data: institutionReport, isLoading: institutionLoading } = useQuery(
    ['institution-report', startDate, endDate],
    async () => {
      const params = new URLSearchParams()
      if (startDate) params.append('start_date', startDate)
      if (endDate) params.append('end_date', endDate)
      const response = await api.get(`/api/reports/institution/summary?${params.toString()}`)
      return response.data
    },
    { enabled: user?.role === 'institution' }
  )

  const { data: consultantReport, isLoading: consultantLoading } = useQuery(
    ['consultant-report', startDate, endDate],
    async () => {
      const params = new URLSearchParams()
      if (startDate) params.append('start_date', startDate)
      if (endDate) params.append('end_date', endDate)
      const response = await api.get(`/api/reports/consultant/summary?${params.toString()}`)
      return response.data
    },
    { enabled: user?.role === 'consultant' }
  )

  const { data: adminReport, isLoading: adminLoading } = useQuery(
    ['admin-report', startDate, endDate],
    async () => {
      const params = new URLSearchParams()
      if (startDate) params.append('start_date', startDate)
      if (endDate) params.append('end_date', endDate)
      const response = await api.get(`/api/reports/admin/summary?${params.toString()}`)
      return response.data
    },
    { enabled: user?.role === 'admin' }
  )

  const isLoading = investorLoading || institutionLoading || consultantLoading || adminLoading
  const report = user?.role === 'investor' 
    ? investorReport 
    : user?.role === 'institution'
    ? institutionReport
    : user?.role === 'consultant'
    ? consultantReport
    : adminReport

  const handlePrint = () => {
    window.print()
  }

  if (isLoading) return <div>Carregando...</div>

  return (
    <div className="reports">
      <Link to="/" className="back-arrow">
        ←
      </Link>
      <div className="reports-header">
        <h1>Relatórios</h1>
        <div className="reports-controls">
          <div className="date-filters">
            <input
              type="date"
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
              placeholder="Data inicial"
            />
            <input
              type="date"
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
              placeholder="Data final"
            />
          </div>
          <button onClick={handlePrint} className="btn-primary">
            Imprimir
          </button>
        </div>
      </div>

      {user?.role === 'investor' && report && (
        <div className="report-content">
          <div className="report-section">
            <h2>Resumo do Investidor</h2>
            <div className="summary-info">
              <div>
                <label>Total de Investimentos</label>
                <p>{report.total_investments}</p>
              </div>
              <div>
                <label>Total Investido</label>
                <p className="highlight">
                  R$ {report.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
            </div>
          </div>

          <div className="report-section">
            <h2>Projetos</h2>
            {report.projects && report.projects.length > 0 ? (
              report.projects.map((projectItem: any) => (
                <div key={projectItem.project.id} className="project-report">
                  <h3>{projectItem.project.name}</h3>
                  <div className="project-details">
                    <div>
                      <label>Total Investido no Projeto</label>
                      <p>R$ {(projectItem.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Meus Investimentos</label>
                      {projectItem.investments && projectItem.investments.length > 0 ? (
                        <ul>
                          {projectItem.investments.map((inv: any) => (
                            <li key={inv.id}>
                              R$ {inv.amount.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} -{' '}
                              {format(new Date(inv.investment_date), "dd/MM/yyyy", { locale: ptBR })}
                            </li>
                          ))}
                        </ul>
                      ) : (
                        <p>Nenhum investimento encontrado</p>
                      )}
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <p className="no-data">Nenhum projeto encontrado no período selecionado.</p>
            )}
          </div>
        </div>
      )}

      {user?.role === 'institution' && report && (
        <div className="report-content">
          <div className="report-section">
            <h2>Resumo da Instituição</h2>
            <div className="summary-info">
              <div>
                <label>Total de Projetos</label>
                <p>{report.total_projects}</p>
              </div>
              <div>
                <label>Total Recebido</label>
                <p className="highlight">
                  R$ {report.total_received.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
            </div>
          </div>

          <div className="report-section">
            <h2>Projetos</h2>
            {report.projects && report.projects.length > 0 ? (
              report.projects.map((projectItem: any) => (
                <div key={projectItem.project.id} className="project-report">
                  <h3>{projectItem.project.name}</h3>
                  <div className="project-details">
                    <div>
                      <label>Status</label>
                      <p>{projectItem.project.status}</p>
                    </div>
                    <div>
                      <label>Total Investido</label>
                      <p>R$ {(projectItem.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Total em Notas Fiscais</label>
                      <p>R$ {(projectItem.total_invoices || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Atividades</label>
                      <p>{projectItem.activities_count || 0}</p>
                    </div>
                    <div>
                      <label>Pessoas Envolvidas</label>
                      <p>{projectItem.people_count || 0}</p>
                    </div>
                    <div>
                      <label>Resultados</label>
                      <p>{projectItem.results_count || 0}</p>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <p className="no-data">Nenhum projeto encontrado no período selecionado.</p>
            )}
          </div>
        </div>
      )}

      {user?.role === 'consultant' && report && (
        <div className="report-content">
          <div className="report-section">
            <h2>Resumo do Consultor</h2>
            <div className="summary-info">
              <div>
                <label>Projetos Acompanhados</label>
                <p>{report.total_projects || 0}</p>
              </div>
              <div>
                <label>Total Investido (Investidor)</label>
                <p className="highlight">
                  R$ {(report.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
            </div>
          </div>

          <div className="report-section">
            <h2>Projetos</h2>
            {report.projects && report.projects.length > 0 ? (
              report.projects.map((projectItem: any) => (
                <div key={projectItem.project.id} className="project-report">
                  <h3>{projectItem.project.name}</h3>
                  <div className="project-details">
                    <div>
                      <label>Investimento do Investidor</label>
                      <p>R$ {(projectItem.investor_investment || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Total Investido</label>
                      <p>R$ {(projectItem.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Total em Notas Fiscais</label>
                      <p>R$ {(projectItem.total_invoices || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Atividades</label>
                      <p>{projectItem.activities_count || 0}</p>
                    </div>
                    <div>
                      <label>Pessoas Envolvidas</label>
                      <p>{projectItem.people_count || 0}</p>
                    </div>
                    <div>
                      <label>Resultados</label>
                      <p>{projectItem.results_count || 0}</p>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <p className="no-data">Nenhum projeto encontrado no período selecionado.</p>
            )}
          </div>
        </div>
      )}

      {user?.role === 'admin' && report && (
        <div className="report-content">
          <div className="report-section">
            <h2>Resumo Geral do Sistema</h2>
            <div className="summary-info">
              <div>
                <label>Total de Projetos</label>
                <p>{report.total_projects || 0}</p>
              </div>
              <div>
                <label>Total Investido</label>
                <p className="highlight">
                  R$ {(report.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
              <div>
                <label>Total em Notas Fiscais</label>
                <p className="highlight">
                  R$ {(report.total_invoices || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </p>
              </div>
            </div>
          </div>

          <div className="report-section">
            <h2>Projetos</h2>
            {report.projects && report.projects.length > 0 ? (
              report.projects.map((projectItem: any) => (
                <div key={projectItem.project.id} className="project-report">
                  <h3>{projectItem.project.name}</h3>
                  <div className="project-details">
                    <div>
                      <label>Status</label>
                      <p>{projectItem.project.status}</p>
                    </div>
                    <div>
                      <label>Total Investido</label>
                      <p>R$ {(projectItem.total_invested || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Total em Notas Fiscais</label>
                      <p>R$ {(projectItem.total_invoices || 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</p>
                    </div>
                    <div>
                      <label>Atividades</label>
                      <p>{projectItem.activities_count || 0}</p>
                    </div>
                    <div>
                      <label>Pessoas Envolvidas</label>
                      <p>{projectItem.people_count || 0}</p>
                    </div>
                    <div>
                      <label>Resultados</label>
                      <p>{projectItem.results_count || 0}</p>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <p className="no-data">Nenhum projeto encontrado no período selecionado.</p>
            )}
          </div>
        </div>
      )}

      {!isLoading && !report && (
        <div className="empty-state">
          <p>Nenhum dado disponível para gerar o relatório.</p>
        </div>
      )}

      {report && (
        <div className="report-footer">
          <p>Relatório gerado em: {format(new Date(report.generated_at), "dd/MM/yyyy 'às' HH:mm", { locale: ptBR })}</p>
        </div>
      )}
    </div>
  )
}

export default Reports




