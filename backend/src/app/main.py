import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.api.v1.router import api_v1_router
from app.core.config import settings
from app.core.seed import seed
from app.shared.db.session import SessionLocal
from app.shared.errors import (
    OLIApplicationError,
    OLIAuthenticationError,
    OLIAuthorizationError,
    OLIConflictError,
    OLINotFoundError,
    OLIValidationError,
)
from app.shared.observability import setup_observability
from app.shared.rate_limit import limiter

logger = logging.getLogger("oli.backend")

# Mapeo único de errores de aplicación a códigos HTTP.
# Ordenado de la subclase más específica a la base.
_ERROR_STATUS_MAP: tuple[tuple[type[OLIApplicationError], int], ...] = (
    (OLINotFoundError, status.HTTP_404_NOT_FOUND),
    (OLIConflictError, status.HTTP_409_CONFLICT),
    (OLIValidationError, status.HTTP_422_UNPROCESSABLE_ENTITY),
    (OLIAuthorizationError, status.HTTP_403_FORBIDDEN),
    (OLIAuthenticationError, status.HTTP_401_UNAUTHORIZED),
)


def _resolve_status(exc: OLIApplicationError) -> int:
    for error_type, status_code in _ERROR_STATUS_MAP:
        if isinstance(exc, error_type):
            return status_code
    return status.HTTP_400_BAD_REQUEST


@asynccontextmanager
async def lifespan(_app: FastAPI):
    session = SessionLocal()
    try:
        seed(session)
        session.commit()
    except Exception:  # noqa: BLE001 - el seed nunca debe tumbar el arranque
        session.rollback()
        logger.exception("Fallo al ejecutar el seed inicial de datos")
    finally:
        session.close()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

    @app.exception_handler(OLIApplicationError)
    async def _application_error_handler(_request: Request, exc: OLIApplicationError) -> JSONResponse:
        # `detail` mantiene compatibilidad con el frontend actual.
        # `code` agrega un identificador estable del tipo de error para clientes/observabilidad.
        return JSONResponse(
            status_code=_resolve_status(exc),
            content={"detail": str(exc), "code": exc.__class__.__name__},
        )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.backend_cors_origins,
        allow_credentials=True,
        allow_methods=settings.cors_allow_methods,
        allow_headers=settings.cors_allow_headers,
        max_age=settings.cors_max_age,
    )
    app.include_router(api_v1_router, prefix=settings.api_v1_prefix)
    setup_observability(app)
    return app


app = create_app()
