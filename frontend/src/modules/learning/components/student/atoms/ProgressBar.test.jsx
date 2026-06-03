import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import ProgressBar from './ProgressBar';

describe('ProgressBar Component', () => {
  it('renders progressbar role', () => {
    const { container } = render(<ProgressBar value={50} />);
    expect(container.querySelector('[role="progressbar"]')).toBeInTheDocument();
  });

  it('sets aria-valuenow correctly', () => {
    const { container } = render(<ProgressBar value={75} />);
    expect(container.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '75');
  });

  it('displays percentage label when showLabel is true', () => {
    render(<ProgressBar value={75} showLabel={true} />);
    expect(screen.getByText('75%')).toBeInTheDocument();
  });

  it('hides label when showLabel is false', () => {
    render(<ProgressBar value={75} showLabel={false} />);
    expect(screen.queryByText('75%')).not.toBeInTheDocument();
  });

  it('clamps value over 100', () => {
    const { container } = render(<ProgressBar value={150} />);
    expect(container.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '100');
  });

  it('clamps negative value to 0', () => {
    const { container } = render(<ProgressBar value={-50} />);
    expect(container.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '0');
  });

  it('applies variant class', () => {
    const { container } = render(<ProgressBar value={50} variant="success" />);
    const fill = container.querySelector('.oli-competence-progress-fill');
    expect(fill).toHaveClass('oli-competence-progress-fill-success');
  });
});
