import { Component } from 'react'

/**
 * Límite de error global. Evita la pantalla blanca cuando un componente
 * lanza durante el render y muestra un estado controlado de recuperación.
 */
export default class ErrorBoundary extends Component {
  constructor(props) {
    super(props)
    this.state = { hasError: false }
  }

  static getDerivedStateFromError() {
    return { hasError: true }
  }

  componentDidCatch(error, info) {
    // Punto único para integrar observabilidad (ej. Sentry) más adelante.
    console.error('OLI ErrorBoundary capturó un error de render:', error, info)
  }

  handleReload = () => {
    this.setState({ hasError: false })
    window.location.assign('/')
  }

  render() {
    if (this.state.hasError) {
      return (
        <main className="error-boundary" role="alert">
          <div className="error-boundary__card">
            <span className="error-boundary__brand">OLI</span>
            <h1 className="error-boundary__title">Algo salió mal</h1>
            <p className="error-boundary__text">
              Ocurrió un error inesperado. Puedes volver al inicio e intentar nuevamente.
            </p>
            <button type="button" className="error-boundary__button" onClick={this.handleReload}>
              Volver al inicio
            </button>
          </div>
        </main>
      )
    }
    return this.props.children
  }
}
