import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import Badge from './Badge';

describe('Badge Component', () => {
  it('renders with correct label', () => {
    render(<Badge label="Dominado" />);
    expect(screen.getByText('Dominado')).toBeInTheDocument();
  });

  it('applies success variant class', () => {
    const { container } = render(<Badge label="Completado" variant="success" />);
    expect(container.querySelector('span')).toHaveClass('oli-badge-success');
  });

  it('applies warning variant class', () => {
    const { container } = render(<Badge label="Refuerzo" variant="warning" />);
    expect(container.querySelector('span')).toHaveClass('oli-badge-warning');
  });

  it('applies info variant class', () => {
    const { container } = render(<Badge label="En Progreso" variant="info" />);
    expect(container.querySelector('span')).toHaveClass('oli-badge-info');
  });

  it('applies neutral variant by default', () => {
    const { container } = render(<Badge label="No Iniciado" />);
    expect(container.querySelector('span')).toHaveClass('oli-badge-neutral');
  });

  it('has correct accessibility attributes', () => {
    render(<Badge label="Completado" />);
    const badge = screen.getByRole('status');
    expect(badge).toHaveAttribute('aria-label', 'Estado: Completado');
  });

  it('always has base oli-badge class', () => {
    const { container } = render(<Badge label="Test" variant="success" />);
    expect(container.querySelector('span')).toHaveClass('oli-badge');
  });
});
