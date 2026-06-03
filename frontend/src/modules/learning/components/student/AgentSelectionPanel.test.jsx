import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import AgentSelectionPanel from './AgentSelectionPanel.jsx'

describe('AgentSelectionPanel', () => {
  it('renderiza el titulo de la seccion', () => {
    render(<AgentSelectionPanel />)
    expect(screen.getByText('Agentes Disponibles')).toBeInTheDocument()
  })

  it('muestra los tres agentes', () => {
    render(<AgentSelectionPanel />)
    expect(screen.getByText('Programación')).toBeInTheDocument()
    expect(screen.getByText('Ciberseguridad')).toBeInTheDocument()
    expect(screen.getByText('Cloud Computing')).toBeInTheDocument()
  })

  it('cada agente tiene estado Activo', () => {
    render(<AgentSelectionPanel />)
    const statuses = screen.getAllByText('Activo')
    expect(statuses).toHaveLength(3)
  })

  it('cada agente tiene rol button y aria-label', () => {
    render(<AgentSelectionPanel />)
    const agents = screen.getAllByRole('button')
    expect(agents).toHaveLength(3)
    expect(agents[0]).toHaveAttribute('aria-label', 'Explorar agente Programación')
  })

  it('renderiza tags de cada agente', () => {
    render(<AgentSelectionPanel />)
    expect(screen.getByText('Python')).toBeInTheDocument()
    expect(screen.getByText('OWASP')).toBeInTheDocument()
    expect(screen.getByText('Docker')).toBeInTheDocument()
  })

  it('tiene seccion con clase oli-three-col', () => {
    const { container } = render(<AgentSelectionPanel />)
    expect(container.querySelector('.oli-three-col')).toBeInTheDocument()
  })
})
