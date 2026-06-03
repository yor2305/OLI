import { render, screen } from '@testing-library/react'
import { describe, expect, it } from 'vitest'

import LoadingScreen from '../shared/components/LoadingScreen.jsx'

describe('LoadingScreen', () => {
  it('muestra el mensaje por defecto', () => {
    render(<LoadingScreen />)
    expect(screen.getByRole('status')).toHaveTextContent('Cargando...')
  })

  it('muestra un mensaje personalizado', () => {
    render(<LoadingScreen message="Verificando sesión..." />)
    expect(screen.getByText('Verificando sesión...')).toBeInTheDocument()
  })
})
