import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import FeedbackPanel from './FeedbackPanel.jsx'

describe('FeedbackPanel', () => {
  it('muestra el titulo de retroalimentacion', () => {
    render(<FeedbackPanel />)
    expect(screen.getByText('Retroalimentación Pedagógica')).toBeInTheDocument()
  })

  it('muestra el numero de competencias dominadas', () => {
    render(<FeedbackPanel masteredCount={3} />)
    expect(screen.getByText(/3 dominadas/)).toBeInTheDocument()
  })

  it('muestra el numero de competencias en refuerzo', () => {
    render(<FeedbackPanel reinforcementCount={2} />)
    expect(screen.getByText(/2 en refuerzo/)).toBeInTheDocument()
  })

  it('muestra la siguiente accion sugerida', () => {
    render(<FeedbackPanel nextAction="Practica variables" />)
    expect(screen.getByText(/Practica variables/)).toBeInTheDocument()
  })

  it('muestra valores por defecto cuando no se proporcionan', () => {
    render(<FeedbackPanel />)
    expect(screen.getByText(/0 dominadas/)).toBeInTheDocument()
    expect(screen.getByText(/0 en refuerzo/)).toBeInTheDocument()
    expect(screen.getByText(/Continúa explorando/)).toBeInTheDocument()
  })

  it('usa aria-labelledby para accesibilidad', () => {
    const { container } = render(<FeedbackPanel />)
    const article = container.querySelector('article')
    expect(article).toHaveAttribute('aria-labelledby', 'feedback-title')
  })
})
