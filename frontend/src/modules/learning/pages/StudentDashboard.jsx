import AssessmentPanel from '../../assessment/components/AssessmentPanel.jsx'
import ActivePathPanel from '../components/student/ActivePathPanel.jsx'
import AgentSelectionPanel from '../components/student/AgentSelectionPanel.jsx'
import DiagnosticPanel from '../components/student/DiagnosticPanel.jsx'
import FeedbackPanel from '../components/student/FeedbackPanel.jsx'
import MetricCard from '../components/student/MetricCard.jsx'
import NextStepPanel from '../components/student/NextStepPanel.jsx'
import ProgressOverviewPanel from '../components/student/ProgressOverviewPanel.jsx'
import RecommendationsPanel from '../components/student/RecommendationsPanel.jsx'
import StudentHero from '../components/student/StudentHero.jsx'
import StudentSidebar from '../components/student/StudentSidebar.jsx'
import { useStudentDashboardData } from '../hooks/useStudentDashboardData.js'

export default function StudentDashboard() {
  const dashboard = useStudentDashboardData()

  return (
    <main className="student-app-shell">
      <StudentSidebar />
      <section className="student-main">
        <StudentHero
          activePath={dashboard.activePath}
          health={dashboard.health}
          loading={dashboard.loading}
          nextAction={dashboard.nextAction}
          selectedUser={dashboard.selectedUser}
        />

        {dashboard.error ? <p className="alert error" role="alert">{dashboard.error}</p> : null}

        <NextStepPanel
          completionRate={dashboard.completionRate}
          nextAction={dashboard.nextAction}
          nextCompetence={dashboard.nextCompetence}
          recommendation={dashboard.nextStepRecommendation}
        />

        <section className="metric-grid" aria-label="Metricas de aprendizaje">
          <MetricCard label="Backend" value={dashboard.health.status} detail={dashboard.health.service} />
          <MetricCard label="Competencias" value={dashboard.competences.length} detail="Catalogo Learning" />
          <MetricCard label="Dominadas" value={dashboard.masteredCount} detail="Con evidencia registrada" />
          <MetricCard label="Evidencias" value={dashboard.evidenceCount} detail="Historial de progreso" />
        </section>

        <section className="student-grid">
          <ActivePathPanel
            activePath={dashboard.activePath}
            paths={dashboard.paths}
            selectedPathId={dashboard.selectedPathId}
            onPathChange={dashboard.setSelectedPathId}
          />
          <AgentSelectionPanel />
          <DiagnosticPanel
            diagnosticSummary={dashboard.diagnosticSummary}
            progressItems={dashboard.progressItems}
            reinforcementCount={dashboard.reinforcementCount}
            startedCount={dashboard.startedCount}
          />
          <ProgressOverviewPanel
            competences={dashboard.competences}
            progressItems={dashboard.progressItems}
            statusLabels={dashboard.statusLabels}
          />
          <RecommendationsPanel competences={dashboard.competences} />
          <FeedbackPanel
            masteredCount={dashboard.masteredCount}
            nextAction={dashboard.nextAction}
            reinforcementCount={dashboard.reinforcementCount}
          />
        </section>

        <AssessmentPanel userId={dashboard.selectedUserId} competences={dashboard.competences} />
      </section>
    </main>
  )
}
