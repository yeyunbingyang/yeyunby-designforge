from fastapi import APIRouter

from app.api.v1.resources import router as resource_router

api_router = APIRouter()
api_router.include_router(resource_router)


@api_router.get("/health", tags=["system"])
def api_health() -> dict[str, str]:
    return {"status": "ok", "service": "designforge-api"}
