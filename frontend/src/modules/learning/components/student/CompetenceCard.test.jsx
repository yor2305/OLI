import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import CompetenceCard from './CompetenceCard';

describe('CompetenceCard Component', () => {
  it('renders competence name', () => {
    render(<CompetenceCard name="Variables y Tipos" />);
    expect(screen.getByText('Variables y Tipos')).toBeInTheDocument();
  });

  it('shows mastered status badge', () => {
    render(<CompetenceCard name="Test" status="mastered" />);
    expect(screen.getByText('Dominado')).toBeInTheDocument();
  });

  it('shows in_progress status badge', () => {
    render(<CompetenceCard name="Test" status="in_progress" />);
    expect(screen.getByText('En Progreso')).toBeInTheDocument();
  });

  it('shows reinforcement status badge', () => {
    render(<CompetenceCard name="Test" status="reinforcement" />);
    expect(screen.getByText('Refuerzo')).toBeInTheDocument();
  });

  it('shows not_started status badge', () => {
    render(<CompetenceCard name="Test" status="not_started" />);
    expect(screen.getByText('No Iniciado')).toBeInTheDocument();
  });

  it('shows progress bar for in_progress', () => {
    const { container } = render(
      <CompetenceCard name="Test" status="in_progress" progress={65} />
    );
    expect(container.querySelector('[role="progressbar"]')).toBeInTheDocument();
  });

  it('hides progress bar for not_started', () => {
    const { container } = render(<CompetenceCard name="Test" status="not_started" />);
    expect(container.querySelector('[role="progressbar"]')).not.toBeInTheDocument();
  });

  it('displays level and evidence count', () => {
    render(<CompetenceCard name="Test" level="INTERMEDIATE" evidenceCount={3} />);
    expect(screen.getByText('INTERMEDIATE')).toBeInTheDocument();
    expect(screen.getByText('3 evidencias')).toBeInTheDocument();
  });

  it('uses singular form for evidence count of 1', () => {
    render(<CompetenceCard name="Test" evidenceCount={1} />);
    expect(screen.getByText('1 evidencia')).toBeInTheDocument();
  });

  it('applies oli-competence base class', () => {
    const { container } = render(<CompetenceCard name="Test" />);
    expect(container.querySelector('.oli-competence')).toBeInTheDocument();
  });
});
