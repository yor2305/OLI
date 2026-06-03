import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import StudentHero from './StudentHero';

describe('StudentHero Component', () => {
  it('renders greeting with student name', () => {
    render(<StudentHero studentName="Juan" />);
    expect(screen.getByText(/¡Hola, Juan!/)).toBeInTheDocument();
  });

  it('displays active path name', () => {
    render(<StudentHero activePath="Python Fundamentals" />);
    expect(screen.getByText('Python Fundamentals')).toBeInTheDocument();
  });

  it('shows progress bar with correct value', () => {
    const { container } = render(<StudentHero progress={65} />);
    const progressBar = container.querySelector('[role="progressbar"]');
    expect(progressBar).toHaveAttribute('aria-valuenow', '65');
  });

  it('displays recommendation text', () => {
    const recommendation = 'Practica bucles for';
    render(<StudentHero recommendation={recommendation} />);
    expect(screen.getByText(recommendation)).toBeInTheDocument();
  });

  it('calls onContinueClick when Continuar Ruta button is clicked', () => {
    const handleClick = vi.fn();
    render(<StudentHero onContinueClick={handleClick} />);
    fireEvent.click(screen.getByText('Continuar Ruta'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('calls onViewAllClick when Ver Todas button is clicked', () => {
    const handleClick = vi.fn();
    render(<StudentHero onViewAllClick={handleClick} />);
    fireEvent.click(screen.getByText('Ver Todas'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('uses default student name when not provided', () => {
    render(<StudentHero />);
    expect(screen.getByText(/¡Hola, Estudiante!/)).toBeInTheDocument();
  });

  it('uses default active path when not provided', () => {
    render(<StudentHero />);
    expect(screen.getByText('Ruta Activa')).toBeInTheDocument();
  });

  it('has correct accessibility structure', () => {
    const { container } = render(<StudentHero studentName="Test" />);
    const heading = container.querySelector('h1');
    expect(heading).toBeInTheDocument();
    expect(heading?.tagName).toBe('H1');
  });

  it('displays buttons with correct aria-labels', () => {
    render(<StudentHero />);
    expect(screen.getByRole('button', { name: /Continuar ruta/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Ver todas las rutas/i })).toBeInTheDocument();
  });
});
