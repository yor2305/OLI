import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import StudentHero from './StudentHero';

describe('StudentHero Component', () => {
  it('renders greeting with student name', () => {
    render(<StudentHero studentName="Juan" />);
    expect(screen.getByText(/¡Hola, Juan!/)).toBeInTheDocument();
  });

  it('uses default name when not provided', () => {
    render(<StudentHero />);
    expect(screen.getByText(/¡Hola, Estudiante!/)).toBeInTheDocument();
  });

  it('displays active path in pill', () => {
    render(<StudentHero activePath="Python Fundamentals" />);
    expect(screen.getByText(/Python Fundamentals/)).toBeInTheDocument();
  });

  it('shows progress bar with correct value', () => {
    const { container } = render(<StudentHero progress={65} />);
    expect(container.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '65');
  });

  it('displays progress percentage value', () => {
    render(<StudentHero progress={42} />);
    expect(screen.getByText('42%')).toBeInTheDocument();
  });

  it('displays recommendation text', () => {
    render(<StudentHero recommendation="Practica más bucles" />);
    expect(screen.getByText('Practica más bucles')).toBeInTheDocument();
  });

  it('calls onContinueClick when continue button clicked', () => {
    const handleClick = vi.fn();
    render(<StudentHero onContinueClick={handleClick} />);
    fireEvent.click(screen.getByLabelText(/Continuar ruta/i));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('calls onViewAllClick when view all button clicked', () => {
    const handleClick = vi.fn();
    render(<StudentHero onViewAllClick={handleClick} />);
    fireEvent.click(screen.getByLabelText(/Ver todas las rutas/i));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });

  it('renders within oli-hero section', () => {
    const { container } = render(<StudentHero />);
    expect(container.querySelector('.oli-hero')).toBeInTheDocument();
  });

  it('renders progress fill with correct width', () => {
    const { container } = render(<StudentHero progress={50} />);
    const fill = container.querySelector('.oli-hero-progress-fill');
    expect(fill).toHaveStyle({ width: '50%' });
  });
});
