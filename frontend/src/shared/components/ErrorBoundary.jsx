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
        <main className="flex min-h-screen items-center justify-center bg-[#f4f7fb] p-8" role="alert">
          <div className="flex max-w-[420px] flex-col items-center gap-3 rounded-[20px] border border-[rgba(45,75,110,0.1)] bg-white p-10 text-center shadow-[0_18px_50px_rgba(61,79,102,0.12)]">
            <span className="text-lg font-bold tracking-[0.18em] text-[#2563eb]">OLI</span>
            <h1 className="m-0 text-[1.4rem] text-gray-800">Algo salió mal</h1>
            <p className="m-0 text-[#4b5a6b]">
              Ocurrió un error inesperado. Puedes volver al inicio e intentar nuevamente.
            </p>
            <button
              type="button"
              className="mt-2 cursor-pointer rounded-xl border-none bg-[#2563eb] px-5 py-2.5 font-semibold text-white transition-colors hover:bg-[#1d4ed8]"
              onClick={this.handleReload}
            >
              Volver al inicio
            </button>
          </div>
        </main>
      )
    }
    return this.props.children
  }
}
