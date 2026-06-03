import { render, screen } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'

import ErrorBoundary from '../shared/components/ErrorBoundary.jsx'

function Boom() {
  throw new Error('explosion de prueba')
}

describe('ErrorBoundary', () => {
  it('renderiza los hijos cuando no hay error', () => {
    render(
      <ErrorBoundary>
        <p>contenido seguro</p>
      </ErrorBoundary>,
    )
    expect(screen.getByText('contenido seguro')).toBeInTheDocument()
  })

  it('muestra el fallback cuando un hijo lanza', () => {
    const spy = vi.spyOn(console, 'error').mockImplementation(() => {})
    render(
      <ErrorBoundary>
        <Boom />
      </ErrorBoundary>,
    )
    expect(screen.getByRole('alert')).toBeInTheDocument()
    expect(screen.getByText('Algo salió mal')).toBeInTheDocument()
    spy.mockRestore()
  })
})
