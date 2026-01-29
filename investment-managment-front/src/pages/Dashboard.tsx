import { useQuery } from 'react-query'
import { useAuth } from '../contexts/AuthContext'
import api from '../services/api'
import { Link } from 'react-router-dom'
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import './Dashboard.css'
import '../styles/back-arrow.css'

const COLORS = ['#667eea', '#f093fb', '#4facfe', '#00f2fe', '#43e97b', '#fa709a']

const Dashboard = () => {
  const { user } = useAuth()

  const { data: investorDashboard, isLoading: investorLoading } = useQuery(
    'investor-dashboard',
    async () => {
      const response = await api.get('/api/dashboards/investor/my-projects')
      return response.data
    },
    { enabled: user?.role === 'investor' }
  )

  const { data: institutionDashboard, isLoading: institutionLoading } = useQuery(
    'institution-dashboard',
    async () => {
      const response = await api.get('/api/dashboards/institution/my-projects')
      return response.data
    },
    { enabled: user?.role === 'institution' }
  )

  const { data: adminDashboard, isLoading: adminLoading } = useQuery(
    'admin-dashboard',
    async () => {
      const response = await api.get('/api/dashboards/admin/all-projects')
      return response.data
    },
    { enabled: user?.role === 'admin' }
  )

  const { data: consultantDashboard, isLoading: consultantLoading } = useQuery(
    'consultant-dashboard',
    async () => {
      const response = await api.get('/api/dashboards/consultant/my-projects')
      return response.data
    },
    { enabled: user?.role === 'consultant' }
  )

  // Dados para gráficos - Investidor
  const { data: investmentsByMonth } = useQuery(
    'investments-by-month',
    async () => {
      const response = await api.get('/api/dashboards/investor/charts/investments-by-month')
      return response.data
    },
    { enabled: user?.role === 'investor' }
  )

  const { data: investmentsByProject } = useQuery(
    'investments-by-project',
    async () => {
      const response = await api.get('/api/dashboards/investor/charts/investments-by-project')
      return response.data
    },
    { enabled: user?.role === 'investor' }
  )

  // Dados para gráficos - Instituição
  const { data: institutionInvestmentsByMonth } = useQuery(
    'institution-investments-by-month',
    async () => {
      const response = await api.get('/api/dashboards/institution/charts/investments-by-month')
      return response.data
    },
    { enabled: user?.role === 'institution' }
  )

  const { data: debitsByMonth } = useQuery(
    'debits-by-month',
    async () => {
      const response = await api.get('/api/dashboards/institution/charts/debits-by-month')
      return response.data
    },
    { enabled: user?.role === 'institution' }
  )

  // Dados para gráficos - Admin
  const { data: adminInvestmentsByMonth } = useQuery(
    'admin-investments-by-month',
    async () => {
      const response = await api.get('/api/dashboards/admin/charts/investments-by-month')
      return response.data
    },
    { enabled: user?.role === 'admin' }
  )

  const { data: adminDebitsByMonth } = useQuery(
    'admin-debits-by-month',
    async () => {
      const response = await api.get('/api/dashboards/admin/charts/debits-by-month')
      return response.data
    },
    { enabled: user?.role === 'admin' }
  )

  const { data: adminInvestmentsByProject } = useQuery(
    'admin-investments-by-project',
    async () => {
      const response = await api.get('/api/dashboards/admin/charts/investments-by-project')
      return response.data
    },
    { enabled: user?.role === 'admin' }
  )

  const isLoading = investorLoading || institutionLoading || adminLoading || consultantLoading
  const dashboard = user?.role === 'investor' 
    ? investorDashboard 
    : user?.role === 'admin' 
    ? adminDashboard 
    : user?.role === 'consultant'
    ? consultantDashboard
    : institutionDashboard

  // Garantir que dashboard seja um array
  const dashboardArray = Array.isArray(dashboard) ? dashboard : []

  // Formatar dados para gráficos
  const formatMonthData = (data: any[]) => {
    if (!data) return []
    return data.map(item => ({
      ...item,
      month: new Date(item.month + '-01').toLocaleDateString('pt-BR', { month: 'short', year: 'numeric' })
    }))
  }

  const formatCurrency = (value: number) => {
    return `R$ ${value.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`
  }

  if (isLoading) {
    return (
      <div className="dashboard">
        <Link to="/" className="back-arrow">←</Link>
        <h1>Dashboard</h1>
        <div style={{ textAlign: 'center', padding: '3rem' }}>Carregando...</div>
      </div>
    )
  }

  if (!user) {
    return (
      <div className="dashboard">
        <Link to="/" className="back-arrow">←</Link>
        <h1>Dashboard</h1>
        <div style={{ textAlign: 'center', padding: '3rem' }}>Usuário não autenticado</div>
      </div>
    )
  }

  return (
    <div className="dashboard">
      <Link to="/" className="back-arrow">
        ←
      </Link>
      <h1>Dashboard</h1>
      <p className="dashboard-subtitle">
        {user?.role === 'investor' 
          ? 'Acompanhe seus investimentos' 
          : user?.role === 'admin'
          ? 'Visão geral de todos os projetos'
          : user?.role === 'consultant'
          ? 'Acompanhe os projetos do investidor'
          : 'Gerencie seus projetos'}
      </p>

      {user?.role === 'investor' && dashboardArray.length > 0 && (
        <div className="dashboard-content">
          <div className="summary-cards">
            <div className="summary-card">
              <h2>Total Investido</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.my_investment || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Projetos Apoiados</h2>
              <p className="summary-value">{dashboardArray.length}</p>
            </div>
          </div>

          {/* Gráficos para Investidor */}
          <div className="charts-grid">
            {investmentsByMonth && investmentsByMonth.length > 0 && (
              <div className="chart-card">
                <h3>Investimentos por Mês</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={formatMonthData(investmentsByMonth)}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis tickFormatter={(value) => `R$ ${(value / 1000).toFixed(0)}k`} />
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                    <Legend />
                    <Line type="monotone" dataKey="amount" stroke="#667eea" strokeWidth={2} name="Investimento" />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            )}

            {investmentsByProject && investmentsByProject.length > 0 && (
              <div className="chart-card">
                <h3>Distribuição por Projeto</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={investmentsByProject}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {investmentsByProject.map((entry: any, index: number) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            )}
          </div>

          <div className="projects-grid">
            {dashboardArray.map((item: any) => (
              <Link key={item.project.id} to={`/projects/${item.project.id}`} className="project-card">
                <h2>{item.project.name}</h2>
                <div className="project-metrics">
                  <div className="metric">
                    <label>Meu Investimento</label>
                    <p className="metric-value">
                      R$ {item.my_investment.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total Investido</label>
                    <p className="metric-value">
                      R$ {item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total em Débitos</label>
                    <p className="metric-value">
                      R$ {item.total_debits?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || '0,00'}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Valor Líquido</label>
                    <p className="metric-value">
                      R$ {item.net_invested?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                </div>
                <div className="project-stats">
                  <span>{item.activities_count} atividades</span>
                  <span>{item.people_count} pessoas</span>
                  <span>{item.results_count} resultados</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}

      {user?.role === 'institution' && dashboardArray.length > 0 && (
        <div className="dashboard-content">
          <div className="summary-cards">
            <div className="summary-card">
              <h2>Total Recebido</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.total_invested || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Projetos Ativos</h2>
              <p className="summary-value">{dashboardArray.length}</p>
            </div>
          </div>

          {/* Gráficos para Instituição */}
          <div className="charts-grid">
            {institutionInvestmentsByMonth && institutionInvestmentsByMonth.length > 0 && (
              <div className="chart-card">
                <h3>Investimentos Recebidos por Mês</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={formatMonthData(institutionInvestmentsByMonth)}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis tickFormatter={(value) => `R$ ${(value / 1000).toFixed(0)}k`} />
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                    <Legend />
                    <Bar dataKey="amount" fill="#667eea" name="Investimento Recebido" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            )}

            {debitsByMonth && debitsByMonth.length > 0 && (
              <div className="chart-card">
                <h3>Débitos por Mês</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={formatMonthData(debitsByMonth)}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis tickFormatter={(value) => `R$ ${(value / 1000).toFixed(0)}k`} />
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                    <Legend />
                    <Line type="monotone" dataKey="amount" stroke="#e74c3c" strokeWidth={2} name="Débitos" />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            )}
          </div>

          <div className="projects-grid">
            {dashboardArray.map((item: any) => (
              <Link key={item.project.id} to={`/projects/${item.project.id}`} className="project-card">
                <h2>{item.project.name}</h2>
                <div className="project-metrics">
                  <div className="metric">
                    <label>Total Investido</label>
                    <p className="metric-value">
                      R$ {item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total em Débitos</label>
                    <p className="metric-value">
                      R$ {item.total_debits?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || '0,00'}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Valor Líquido</label>
                    <p className="metric-value">
                      R$ {item.net_invested?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                </div>
                <div className="project-stats">
                  <span>{item.activities_count} atividades</span>
                  <span>{item.people_count} pessoas</span>
                  <span>{item.results_count} resultados</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}

      {user?.role === 'admin' && dashboardArray.length > 0 && (
        <div className="dashboard-content">
          <div className="summary-cards">
            <div className="summary-card">
              <h2>Total Investido (Geral)</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.total_invested || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Total de Projetos</h2>
              <p className="summary-value">{dashboardArray.length}</p>
            </div>
            <div className="summary-card">
              <h2>Total em Débitos</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.total_debits || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Valor Líquido Total</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.net_invested || item.total_invested || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
          </div>

          {/* Gráficos para Admin */}
          <div className="charts-grid">
            {adminInvestmentsByMonth && adminInvestmentsByMonth.length > 0 && (
              <div className="chart-card">
                <h3>Investimentos por Mês (Todos)</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={formatMonthData(adminInvestmentsByMonth)}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis tickFormatter={(value) => `R$ ${(value / 1000).toFixed(0)}k`} />
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                    <Legend />
                    <Bar dataKey="amount" fill="#667eea" name="Investimento" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            )}

            {adminDebitsByMonth && adminDebitsByMonth.length > 0 && (
              <div className="chart-card">
                <h3>Débitos por Mês (Todos)</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={formatMonthData(adminDebitsByMonth)}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis tickFormatter={(value) => `R$ ${(value / 1000).toFixed(0)}k`} />
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                    <Legend />
                    <Line type="monotone" dataKey="amount" stroke="#e74c3c" strokeWidth={2} name="Débitos" />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            )}

            {adminInvestmentsByProject && adminInvestmentsByProject.length > 0 && (
              <div className="chart-card">
                <h3>Distribuição por Projeto</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={adminInvestmentsByProject}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {adminInvestmentsByProject.map((entry: any, index: number) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip formatter={(value: number) => formatCurrency(value)} />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            )}
          </div>

          <div className="projects-grid">
            {dashboardArray.map((item: any) => (
              <Link key={item.project.id} to={`/projects/${item.project.id}`} className="project-card">
                <h2>{item.project.name}</h2>
                <div className="project-metrics">
                  <div className="metric">
                    <label>Total Investido</label>
                    <p className="metric-value">
                      R$ {item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total em Débitos</label>
                    <p className="metric-value">
                      R$ {item.total_debits?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || '0,00'}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Valor Líquido</label>
                    <p className="metric-value">
                      R$ {item.net_invested?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                </div>
                <div className="project-stats">
                  <span>{item.activities_count} atividades</span>
                  <span>{item.people_count} pessoas</span>
                  <span>{item.results_count} resultados</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}

      {user?.role === 'consultant' && dashboardArray.length > 0 && (
        <div className="dashboard-content">
          <div className="summary-cards">
            <div className="summary-card">
              <h2>Total Investido (Investidor)</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.investor_investment || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Projetos Acompanhados</h2>
              <p className="summary-value">{dashboardArray.length}</p>
            </div>
            <div className="summary-card">
              <h2>Total em Débitos</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.total_debits || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
            <div className="summary-card">
              <h2>Valor Líquido Total</h2>
              <p className="summary-value">
                R$ {dashboardArray.reduce((sum: number, item: any) => sum + (item.net_invested || item.total_invested || 0), 0).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
              </p>
            </div>
          </div>

          <div className="projects-grid">
            {dashboardArray.map((item: any) => (
              <Link key={item.project.id} to={`/projects/${item.project.id}`} className="project-card">
                <h2>{item.project.name}</h2>
                <div className="project-metrics">
                  <div className="metric">
                    <label>Investimento do Investidor</label>
                    <p className="metric-value">
                      R$ {item.investor_investment?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || '0,00'}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total Investido</label>
                    <p className="metric-value">
                      R$ {item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Total em Débitos</label>
                    <p className="metric-value">
                      R$ {item.total_debits?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || '0,00'}
                    </p>
                  </div>
                  <div className="metric">
                    <label>Valor Líquido</label>
                    <p className="metric-value">
                      R$ {item.net_invested?.toLocaleString('pt-BR', { minimumFractionDigits: 2 }) || item.total_invested.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                    </p>
                  </div>
                </div>
                <div className="project-stats">
                  <span>{item.activities_count} atividades</span>
                  <span>{item.people_count} pessoas</span>
                  <span>{item.results_count} resultados</span>
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}

      {(!dashboardArray || dashboardArray.length === 0) && !isLoading && (
        <div className="empty-state">
          <p>Nenhum dado disponível no dashboard</p>
        </div>
      )}
    </div>
  )
}

export default Dashboard
