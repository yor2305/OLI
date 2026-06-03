import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import CompetenceCard from './CompetenceCard';

describe('CompetenceCard Component', () => {
  it('renders competence name', () => {
    render(<CompetenceCard name="Variables y Tipos" />);
    expect(screen.getByText('Variables y Tipos')).toBeInTheDocument();
  });

  it('displays mastered status badge', () => {
    render(<CompetenceCard name="Test" status="mastered" />);
    expect(screen.getByText('Dominado')).toBeInTheDocument();
  });

  it('displays in_progress status badge', () => {
    render(<CompetenceCard name="Test" status="in_progress" />);
    expect(screen.getByText('En Progreso')).toBeInTheDocument();
  });

  it('displays reinforcement status badge', () => {
    render(<CompetenceCard name="Test" status="reinforcement" />);
    expect(screen.getByText('Refuerzo')).toBeInTheDocument();
  });

  it('displays not_started status badge', () => {
    render(<CompetenceCard name="Test" status="not_started" />);
    expect(screen.getByText('No Iniciado')).toBeInTheDocument();
  });

  it('shows progress bar for non-mastered items', () => {
    const { container } = render(
      <CompetenceCard name="Test" status="in_progress" progress={65} />
    );
    const progressBar = container.querySelector('[role="progressbar"]');
    expect(progressBar).toBeInTheDocument();
  });

  it('hides progress bar for not_started status', () => {
    const { container } = render(
      <CompetenceCard name="Test" status="not_started" progress={0} />
    );
    const progressBar = container.querySelector('[role="progressbar"]');
    expect(progressBar).not.toBeInTheDocument();
  });

  it('displays level and evidence count', () => {
    render(
      <CompetenceCard 
        name="Test" 
        level="INTERMEDIATE" 
        evidenceCount={3}
      />
    );
    expect(screen.getByText('INTERMEDIATE')).toBeInTheDocument();
    expect(screen.getByText('3 evidencias')).toBeInTheDocument();
  });

  it('displays singular "evidencia" for count of 1', () => {
    render(<CompetenceCard name="Test" evidenceCount={1} />);
    expect(screen.getByText('1 evidencia')).toBeInTheDocument();
  });

  it('uses elevated variant for mastered status', () => {
    const { container } = render(
      <CompetenceCard name="Test" status="mastered" />
    );
    const card = container.querySelector('[role="article"]');
    expect(card).toHaveClass('border-green-200');
  });
});
