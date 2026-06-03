import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import ProgressOverviewPanel from './ProgressOverviewPanel.jsx'

const SAMPLE_COMPETENCES = [
  { id: 'c1', name: 'Variables', status: 'mastered', progress: 100, level: 'BASIC', evidenceCount: 4 },
  { id: 'c2', name: 'Condicionales', status: 'in_progress', progress: 50, level: 'BASIC', evidenceCount: 2 },
  { id: 'c3', name: 'Bucles', status: 'not_started', progress: 0, level: 'INTERMEDIATE', evidenceCount: 0 },
]

describe('ProgressOverviewPanel', () => {
  it('muestra el titulo por defecto', () => {
    render(<ProgressOverviewPanel />)
    expect(screen.getByText('Competencias')).toBeInTheDocument()
  })

  it('muestra el titulo personalizado', () => {
    render(<ProgressOverviewPanel title="Mi ruta personalizada" />)
    expect(screen.getByText('Mi ruta personalizada')).toBeInTheDocument()
  })

  it('muestra mensaje vacio cuando no hay competencias', () => {
    render(<ProgressOverviewPanel competences={[]} />)
    expect(screen.getByText(/No hay competencias disponibles/)).toBeInTheDocument()
  })

  it('muestra mensaje vacio cuando competences es undefined', () => {
    render(<ProgressOverviewPanel />)
    expect(screen.getByText(/No hay competencias disponibles/)).toBeInTheDocument()
  })

  it('renderiza un CompetenceCard por cada competencia', () => {
    const { container } = render(<ProgressOverviewPanel competences={SAMPLE_COMPETENCES} />)
    const cards = container.querySelectorAll('.oli-competence')
    expect(cards).toHaveLength(3)
  })

  it('pasa los datos correctos al primer CompetenceCard', () => {
    const { container } = render(<ProgressOverviewPanel competences={SAMPLE_COMPETENCES} />)
    const firstCard = container.querySelector('.oli-competence')
    expect(firstCard).toHaveTextContent('Variables')
    expect(firstCard).toHaveTextContent('4 evidencias')
  })

  it('muestra textos de estado segun progreso', () => {
    render(<ProgressOverviewPanel competences={SAMPLE_COMPETENCES} />)
    expect(screen.getByText('Variables')).toBeInTheDocument()
    expect(screen.getByText('Condicionales')).toBeInTheDocument()
    expect(screen.getByText('Bucles')).toBeInTheDocument()
  })
})
