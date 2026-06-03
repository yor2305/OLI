"""Configuración global de pruebas backend.

Desactiva el rate limiting para evitar falsos 429 cuando la suite ejecuta
múltiples llamadas a endpoints limitados (login, registro) en el mismo proceso.
"""
from app.main import app


def pytest_configure() -> None:
    app.state.limiter.enabled = False
