import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import ProgressBar from './ProgressBar';

describe('ProgressBar Component', () => {
  it('renders progress bar with correct initial value', () => {
    const { container } = render(<ProgressBar value={50} showLabel={true} />);
    const progressBar = container.querySelector('[role="progressbar"]');
    expect(progressBar).toHaveAttribute('aria-valuenow', '50');
  });

  it('displays percentage label when showLabel is true', () => {
    render(<ProgressBar value={75} showLabel={true} />);
    expect(screen.getByText('75%')).toBeInTheDocument();
  });

  it('hides percentage label when showLabel is false', () => {
    render(<ProgressBar value={75} showLabel={false} />);
    expect(screen.queryByText('75%')).not.toBeInTheDocument();
  });

  it('clamps value between 0 and 100', () => {
    const { container: containerOver } = render(<ProgressBar value={150} />);
    expect(containerOver.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '100');

    const { container: containerUnder } = render(<ProgressBar value={-50} />);
    expect(containerUnder.querySelector('[role="progressbar"]')).toHaveAttribute('aria-valuenow', '0');
  });

  it('applies correct color variant classes', () => {
    const { container } = render(<ProgressBar value={50} variant="success" />);
    const fillBar = container.querySelector('div[style*="width"]');
    expect(fillBar).toHaveClass('bg-green-600');
  });

  it('applies correct size classes', () => {
    const { container } = render(<ProgressBar value={50} size="lg" />);
    const progressContainer = container.querySelector('div.rounded-full');
    expect(progressContainer).toHaveClass('h-3.5');
  });

  it('has accessibility attributes set correctly', () => {
    const { container } = render(<ProgressBar value={65} />);
    const progressBar = container.querySelector('[role="progressbar"]');
    expect(progressBar).toHaveAttribute('aria-valuemin', '0');
    expect(progressBar).toHaveAttribute('aria-valuemax', '100');
    expect(progressBar).toHaveAttribute('aria-valuenow', '65');
  });
});
