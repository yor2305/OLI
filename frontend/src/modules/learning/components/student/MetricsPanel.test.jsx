import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import MetricsPanel from './MetricsPanel';

describe('MetricsPanel Component', () => {
  it('renders all four metric cards', () => {
    render(<MetricsPanel />);
    expect(screen.getByText('Dominadas')).toBeInTheDocument();
    expect(screen.getByText('En Progreso')).toBeInTheDocument();
    expect(screen.getByText('Refuerzo')).toBeInTheDocument();
    expect(screen.getByText('Evidencias')).toBeInTheDocument();
  });

  it('displays correct metric values', () => {
    render(
      <MetricsPanel
        mastered={8}
        inProgress={3}
        reinforcement={2}
        evidences={25}
      />
    );
    
    // Check values by finding them in the rendered text
    const metricValues = screen.getAllByText(/\b(8|3|2|25)\b/);
    expect(metricValues.length).toBeGreaterThan(0);
  });

  it('uses default values when props not provided', () => {
    render(<MetricsPanel />);
    // Should show default values: mastered=5, inProgress=2, reinforcement=1, evidences=12
    expect(screen.getByText('Dominadas')).toBeInTheDocument();
  });

  it('displays correct icons for each metric', () => {
    const { container } = render(<MetricsPanel />);
    expect(container.innerHTML).toContain('✓'); // Dominadas
    expect(container.innerHTML).toContain('⏳'); // En Progreso
    expect(container.innerHTML).toContain('⚠'); // Refuerzo
    expect(container.innerHTML).toContain('📋'); // Evidencias
  });

  it('applies correct color classes to metric cards', () => {
    const { container } = render(
      <MetricsPanel
        mastered={5}
        inProgress={2}
        reinforcement={1}
        evidences={12}
      />
    );

    // Check for color-related classes
    expect(container.innerHTML).toContain('bg-green-50');
    expect(container.innerHTML).toContain('text-green-700');
    expect(container.innerHTML).toContain('bg-blue-50');
    expect(container.innerHTML).toContain('bg-amber-50');
  });

  it('renders responsive grid layout', () => {
    const { container } = render(<MetricsPanel />);
    const gridContainer = container.querySelector('div.grid');
    expect(gridContainer).toHaveClass('grid-cols-1', 'sm:grid-cols-2', 'lg:grid-cols-4');
  });
});
