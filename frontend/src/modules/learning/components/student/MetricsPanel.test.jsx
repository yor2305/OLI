import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import MetricsPanel from './MetricsPanel';

describe('MetricsPanel Component', () => {
  it('renders all four metric labels', () => {
    render(<MetricsPanel />);
    expect(screen.getByText('Dominadas')).toBeInTheDocument();
    expect(screen.getByText('En Progreso')).toBeInTheDocument();
    expect(screen.getByText('Refuerzo')).toBeInTheDocument();
    expect(screen.getByText('Evidencias')).toBeInTheDocument();
  });

  it('displays correct mastered value', () => {
    render(<MetricsPanel mastered={8} inProgress={3} reinforcement={2} evidences={25} />);
    expect(screen.getByText('8')).toBeInTheDocument();
    expect(screen.getByText('3')).toBeInTheDocument();
    expect(screen.getByText('2')).toBeInTheDocument();
    expect(screen.getByText('25')).toBeInTheDocument();
  });

  it('uses default values of 0', () => {
    const { container } = render(<MetricsPanel />);
    const values = container.querySelectorAll('.oli-metric-value');
    expect(values).toHaveLength(4);
    values.forEach((v) => expect(v.textContent).toBe('0'));
  });

  it('renders metric grid container', () => {
    const { container } = render(<MetricsPanel />);
    expect(container.querySelector('.oli-metrics-grid')).toBeInTheDocument();
  });

  it('renders 4 metric cards', () => {
    const { container } = render(<MetricsPanel />);
    expect(container.querySelectorAll('.oli-metric')).toHaveLength(4);
  });

  it('applies icon variant classes', () => {
    const { container } = render(<MetricsPanel />);
    expect(container.querySelector('.oli-metric-icon-success')).toBeInTheDocument();
    expect(container.querySelector('.oli-metric-icon-info')).toBeInTheDocument();
    expect(container.querySelector('.oli-metric-icon-warning')).toBeInTheDocument();
    expect(container.querySelector('.oli-metric-icon-cyan')).toBeInTheDocument();
  });
});
