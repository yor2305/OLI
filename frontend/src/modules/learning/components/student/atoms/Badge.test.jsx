import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import Badge from './Badge';

describe('Badge Component', () => {
  it('renders with correct label', () => {
    render(<Badge label="Dominado" />);
    expect(screen.getByText('Dominado')).toBeInTheDocument();
  });

  it('applies success variant styles', () => {
    const { container } = render(<Badge label="Completado" variant="success" />);
    expect(container.querySelector('span')).toHaveClass('bg-green-50', 'text-green-700');
  });

  it('applies warning variant styles', () => {
    const { container } = render(<Badge label="Refuerzo" variant="warning" />);
    expect(container.querySelector('span')).toHaveClass('bg-amber-50', 'text-amber-700');
  });

  it('applies info variant styles', () => {
    const { container } = render(<Badge label="En Progreso" variant="info" />);
    expect(container.querySelector('span')).toHaveClass('bg-blue-50', 'text-blue-700');
  });

  it('applies neutral variant styles by default', () => {
    const { container } = render(<Badge label="No Iniciado" />);
    expect(container.querySelector('span')).toHaveClass('bg-gray-100', 'text-gray-700');
  });

  it('supports different sizes', () => {
    const { container: smContainer } = render(<Badge label="Small" size="sm" />);
    expect(smContainer.querySelector('span')).toHaveClass('px-2', 'py-1');

    const { container: lgContainer } = render(<Badge label="Large" size="lg" />);
    expect(lgContainer.querySelector('span')).toHaveClass('px-4', 'py-2');
  });

  it('has correct accessibility attributes', () => {
    render(<Badge label="Completado" />);
    const badge = screen.getByRole('status');
    expect(badge).toHaveAttribute('aria-label', 'Estado: Completado');
  });
});
