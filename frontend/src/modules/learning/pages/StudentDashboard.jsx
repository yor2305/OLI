import React, { useState, useEffect } from 'react';
import StudentHero from '../components/student/StudentHero.jsx';
import MetricsPanel from '../components/student/MetricsPanel.jsx';
import ProgressOverviewPanel from '../components/student/ProgressOverviewPanel.jsx';
import AgentSelectionPanel from '../components/student/AgentSelectionPanel.jsx';
import NextStepPanel from '../components/student/NextStepPanel.jsx';
import DiagnosticPanel from '../components/student/DiagnosticPanel.jsx';
import FeedbackPanel from '../components/student/FeedbackPanel.jsx';
import AssessmentPanel from '../../assessment/components/AssessmentPanel.jsx';
import StudentSidebar from '../components/student/StudentSidebar.jsx';
import { useStudentDashboardData } from '../hooks/useStudentDashboardData.js';
import '../styles/student-dashboard.css';

/**
 * StudentDashboard — Página principal de aprendizaje del estudiante
 * 
 * Arquitectura:
 * - Header: Estado y perfil
 * - Sidebar: Navegación principal
 * - Main Content:
 *   1. StudentHero: Bienvenida + ruta activa + progreso
 *   2. MetricsPanel: 4 KPIs (dominadas, en progreso, refuerzo, evidencias)
 *   3. AgentSelectionPanel: 3 agentes especializados
 *   4. ProgressOverviewPanel: Grid de competencias
 *   5. NextStepPanel + DiagnosticPanel: Recomendación + diagnóstico
 *   6. FeedbackPanel + AssessmentPanel: Retroalimentación y evaluación
 */
export default function StudentDashboard() {
  const dashboard = useStudentDashboardData();
  const [activeNavItem, setActiveNavItem] = useState('inicio');

  if (dashboard.loading) {
    return (
      <div className="student-dashboard-bg">
        <div className="student-dashboard-loading">
          <div className="student-dashboard-skeleton" style={{ width: '100%', height: '400px', borderRadius: '8px' }} />
        </div>
      </div>
    );
  }

  // Mapear progreso a estados de competencia
  const competencesWithStatus = (dashboard.competences || []).map((comp) => {
    const progress = dashboard.progressItems?.find(p => p.competence_id === comp.id);
    return {
      id: comp.id,
      name: comp.name,
      status: progress?.status || 'not_started',
      progress: progress ? Math.min(100, (progress.evidence_count || 0) * 25) : 0,
      level: comp.level || 'BASIC',
      evidenceCount: progress?.evidence_count || 0,
    };
  });

  return (
    <div className="student-dashboard-bg">
      <div className="student-dashboard-container">
        {/* Header */}
        <header className="student-dashboard-header">
          <div>
            <div className="student-dashboard-header-logo">OLI</div>
            <h1>Panel de Estudiante</h1>
          </div>
          <div className="student-dashboard-header-user">
            <div className="student-dashboard-header-status">
              {dashboard.health?.status === 'connected' ? 'En Línea' : 'Sin conexión'}
            </div>
            <span>{dashboard.selectedUser?.name || 'Estudiante'}</span>
            <button onClick={() => {}}>Cerrar Sesión</button>
          </div>
        </header>

        {/* Sidebar */}
        <aside className="student-sidebar">
          <nav>
            {[
              { id: 'inicio', label: 'Inicio', icon: '⌂' },
              { id: 'agentes', label: 'Agentes', icon: '⚡' },
              { id: 'rutas', label: 'Rutas', icon: '🗺' },
              { id: 'progreso', label: 'Progreso', icon: '📊' },
              { id: 'ejercicios', label: 'Ejercicios', icon: '📝' },
              { id: 'evaluacion', label: 'Evaluación', icon: '✓' },
              { id: 'conocimiento', label: 'Conocimiento', icon: '📚' },
            ].map((item) => (
              <a
                key={item.id}
                href="#"
                onClick={(e) => {
                  e.preventDefault();
                  setActiveNavItem(item.id);
                }}
                className={`student-sidebar-item ${activeNavItem === item.id ? 'active' : ''}`}
              >
                <span>{item.icon}</span>
                {item.label}
              </a>
            ))}
          </nav>
        </aside>

        {/* Main Content */}
        <main className="student-dashboard-main">
          {/* Error Handling */}
          {dashboard.error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700" role="alert">
              {dashboard.error}
            </div>
          )}

          {/* Section 1: Hero */}
          <section className="student-dashboard-section">
            <StudentHero
              studentName={dashboard.selectedUser?.name}
              activePath={dashboard.activePath?.name}
              progress={
                dashboard.activePath && dashboard.pathDetails
                  ? (dashboard.pathDetails.mastered_count / dashboard.pathDetails.total_competences) * 100
                  : 0
              }
              recommendation={dashboard.nextStepRecommendation?.description || 'Continúa practicando'}
            />
          </section>

          {/* Section 2: Metrics */}
          <section className="student-dashboard-section">
            <MetricsPanel
              mastered={dashboard.masteredCount || 0}
              inProgress={dashboard.progressItems?.filter(p => p.status === 'in_progress').length || 0}
              reinforcement={dashboard.reinforcementCount || 0}
              evidences={dashboard.evidenceCount || 0}
            />
          </section>

          {/* Section 3: Agents */}
          <section className="student-dashboard-section">
            <AgentSelectionPanel />
          </section>

          {/* Section 4: Progress Overview */}
          <section className="student-dashboard-section">
            <ProgressOverviewPanel
              competences={competencesWithStatus}
              title={`Competencias ${dashboard.activePath?.name ? `de ${dashboard.activePath.name}` : ''}`}
            />
          </section>

          {/* Section 5: Two-Column Layout */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Left: Next Step */}
            <section className="student-dashboard-section">
              <NextStepPanel
                recommendation={dashboard.nextStepRecommendation?.description}
                action={dashboard.nextStepRecommendation?.action}
              />
            </section>

            {/* Right: Diagnostic */}
            <section className="student-dashboard-section">
              <DiagnosticPanel
                diagnosticSummary={dashboard.diagnosticSummary}
                level={dashboard.diagnosticSummary?.level}
                strengths={dashboard.diagnosticSummary?.strengths}
                reinforcement={dashboard.diagnosticSummary?.reinforcement}
              />
            </section>
          </div>

          {/* Section 6: Feedback & Assessment */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Left: Feedback */}
            <section className="student-dashboard-section">
              <FeedbackPanel
                masteredCount={dashboard.masteredCount}
                reinforcementCount={dashboard.reinforcementCount}
                feedback={dashboard.feedback}
              />
            </section>

            {/* Right: Assessment */}
            <section className="student-dashboard-section">
              <AssessmentPanel
                userId={dashboard.selectedUserId}
                competences={dashboard.competences}
              />
            </section>
          </div>
        </main>
      </div>
    </div>
  );
}
