import React, { useState } from 'react';
import StudentHero from '../components/student/StudentHero.jsx';
import MetricsPanel from '../components/student/MetricsPanel.jsx';
import ProgressOverviewPanel from '../components/student/ProgressOverviewPanel.jsx';
import AgentSelectionPanel from '../components/student/AgentSelectionPanel.jsx';
import NextStepPanel from '../components/student/NextStepPanel.jsx';
import DiagnosticPanel from '../components/student/DiagnosticPanel.jsx';
import FeedbackPanel from '../components/student/FeedbackPanel.jsx';
import AssessmentPanel from '../../assessment/components/AssessmentPanel.jsx';
import { useStudentDashboardData } from '../hooks/useStudentDashboardData.js';
import { useAuth } from '../../../shared/auth/AuthContext.jsx';
import '../styles/student-dashboard.css';

const NAV_ITEMS = [
  { id: 'inicio', label: 'Inicio', icon: '⌂' },
  { id: 'agentes', label: 'Agentes', icon: '◉' },
  { id: 'rutas', label: 'Rutas', icon: '↗' },
  { id: 'progreso', label: 'Progreso', icon: '◐' },
  { id: 'ejercicios', label: 'Ejercicios', icon: '✎' },
  { id: 'evaluacion', label: 'Evaluación', icon: '✓' },
  { id: 'conocimiento', label: 'Conocimiento', icon: '◈' },
];

/**
 * StudentDashboard — Premium Learning Dashboard
 *
 * Diseño inspirado en Linear / Vercel / Stripe Dashboard
 * - Sidebar oscuro con navegación
 * - Topbar con breadcrumbs
 * - Hero con gradient mesh y progreso destacado
 * - Métricas con glassmorphism
 * - Agentes con accent colors
 * - Progreso con barras animadas
 */
export default function StudentDashboard() {
  const dashboard = useStudentDashboardData();
  const { logout } = useAuth();
  const [activeNav, setActiveNav] = useState('inicio');

  if (dashboard.loading) {
    return (
      <div className="oli-loading">
        <div className="oli-loading-spinner" aria-label="Cargando dashboard" />
      </div>
    );
  }

  // Construir competencias con estado de progreso
  const competencesWithStatus = (dashboard.competences || []).map((comp) => {
    const progress = (dashboard.progressItems || []).find((p) => p.competence_id === comp.id);
    return {
      id: comp.id,
      name: comp.name,
      status: progress?.status?.toLowerCase() || 'not_started',
      progress: progress ? Math.min(100, (progress.evidence_count || 0) * 25) : 0,
      level: comp.level || 'BASIC',
      evidenceCount: progress?.evidence_count || 0,
    };
  });

  const studentName = dashboard.selectedUser?.name?.split(' ')[0] || 'Estudiante';
  const studentInitial = (dashboard.selectedUser?.name || 'E').charAt(0).toUpperCase();

  return (
    <div className="oli-dashboard">
      {/* Sidebar */}
      <aside className="oli-sidebar" aria-label="Navegación principal">
        <div className="oli-sidebar-brand">
          <div className="oli-sidebar-logo">OLI</div>
          <div className="oli-sidebar-brand-text">
            <span className="oli-sidebar-brand-name">Learning Intelligence</span>
            <span className="oli-sidebar-brand-tagline">Adaptive Education</span>
          </div>
        </div>

        <div className="oli-sidebar-section-label">Workspace</div>

        <nav className="oli-sidebar-nav">
          {NAV_ITEMS.map((item) => (
            <button
              key={item.id}
              type="button"
              className={`oli-sidebar-item ${activeNav === item.id ? 'active' : ''}`}
              onClick={() => setActiveNav(item.id)}
              style={{ position: 'relative' }}
            >
              <span className="oli-sidebar-item-icon">{item.icon}</span>
              {item.label}
            </button>
          ))}
        </nav>

        <div className="oli-sidebar-footer">
          <div className="oli-sidebar-user">
            <div className="oli-sidebar-user-avatar">{studentInitial}</div>
            <div className="oli-sidebar-user-info">
              <div className="oli-sidebar-user-name">
                {dashboard.selectedUser?.name || 'Estudiante'}
              </div>
              <div className="oli-sidebar-user-status">En línea</div>
            </div>
          </div>
        </div>
      </aside>

      {/* Mobile Nav */}
      <nav className="oli-mobile-nav" aria-label="Navegación móvil">
        {NAV_ITEMS.slice(0, 5).map((item) => (
          <button
            key={item.id}
            type="button"
            className={`oli-mobile-nav-item ${activeNav === item.id ? 'active' : ''}`}
            onClick={() => setActiveNav(item.id)}
          >
            <span style={{ fontSize: '18px' }}>{item.icon}</span>
            <span>{item.label}</span>
          </button>
        ))}
      </nav>

      {/* Main Content */}
      <main className="oli-main">
        {/* Topbar */}
        <header className="oli-topbar">
          <div className="oli-topbar-title">
            <span style={{ color: 'var(--oli-text-tertiary)' }}>Dashboard</span>
            <span className="oli-topbar-title-divider">/</span>
            <span>Inicio</span>
          </div>
          <div className="oli-topbar-actions">
            <button type="button" className="oli-topbar-button" onClick={logout}>
              Cerrar sesión
            </button>
          </div>
        </header>

        {/* Content */}
        <div className="oli-content">
          {dashboard.error && (
            <div className="oli-alert oli-alert-error" role="alert">
              {dashboard.error}
            </div>
          )}

          {/* Hero */}
          <StudentHero
            studentName={studentName}
            activePath={dashboard.activePath?.name || 'Sin ruta activa'}
            progress={dashboard.completionRate || 0}
            recommendation={
              dashboard.nextStepRecommendation?.description ||
              'Continúa explorando tu ruta. Cada práctica te acerca al dominio.'
            }
          />

          {/* Métricas */}
          <section>
            <div className="oli-section-header">
              <div>
                <div className="oli-section-eyebrow">Resumen</div>
                <h2 className="oli-section-title">Tu Progreso</h2>
                <p className="oli-section-description">
                  Indicadores clave de tu aprendizaje en tiempo real.
                </p>
              </div>
            </div>
            <MetricsPanel
              mastered={dashboard.masteredCount || 0}
              inProgress={dashboard.startedCount || 0}
              reinforcement={dashboard.reinforcementCount || 0}
              evidences={dashboard.evidenceCount || 0}
            />
          </section>

          {/* Agentes */}
          <AgentSelectionPanel />

          {/* Progreso de Competencias */}
          <ProgressOverviewPanel
            competences={competencesWithStatus}
            title={
              dashboard.activePath?.name
                ? `Competencias de ${dashboard.activePath.name}`
                : 'Tus Competencias'
            }
          />

          {/* Two-Column Layout */}
          <section>
            <div className="oli-section-header">
              <div>
                <div className="oli-section-eyebrow">Insights</div>
                <h2 className="oli-section-title">Recomendaciones</h2>
              </div>
            </div>
            <div className="oli-two-col">
              <NextStepPanel
                nextAction={dashboard.nextAction}
                nextCompetence={dashboard.nextCompetence}
                completionRate={dashboard.completionRate || 0}
                recommendation={dashboard.nextStepRecommendation}
              />
              <DiagnosticPanel
                diagnosticSummary={dashboard.diagnosticSummary}
                progressItems={dashboard.progressItems || []}
                startedCount={dashboard.startedCount || 0}
                reinforcementCount={dashboard.reinforcementCount || 0}
              />
            </div>
          </section>

          {/* Feedback */}
          <FeedbackPanel
            masteredCount={dashboard.masteredCount || 0}
            nextAction={dashboard.nextAction}
            reinforcementCount={dashboard.reinforcementCount || 0}
          />

          {/* Assessment */}
          <section>
            <div className="oli-section-header">
              <div>
                <div className="oli-section-eyebrow">Práctica</div>
                <h2 className="oli-section-title">Evaluación y Ejercicios</h2>
                <p className="oli-section-description">
                  Pon a prueba tus competencias con ejercicios reales.
                </p>
              </div>
            </div>
            <div className="oli-card">
              <AssessmentPanel
                userId={dashboard.selectedUserId}
                competences={dashboard.competences}
              />
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}
