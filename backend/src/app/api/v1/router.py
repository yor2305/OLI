from fastapi import APIRouter

from app.api.v1.health import router as health_router
from app.modules.agents.presentation.routes import router as agents_router
from app.modules.analytics.presentation.routes import router as analytics_router
from app.modules.knowledge.presentation.routes import router as knowledge_router
from app.modules.assessment.presentation.routes import router as assessment_router
from app.modules.identity.presentation.routes import router as identity_router
from app.modules.learning.presentation.routes import router as learning_router

api_v1_router = APIRouter()
api_v1_router.include_router(health_router)
api_v1_router.include_router(identity_router)
api_v1_router.include_router(learning_router)
api_v1_router.include_router(assessment_router)
api_v1_router.include_router(agents_router)
api_v1_router.include_router(knowledge_router)
api_v1_router.include_router(analytics_router)
