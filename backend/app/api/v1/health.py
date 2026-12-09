import logging

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

router = APIRouter()
logger = logging.getLogger(__name__)

async def ping_mongodb(request: Request):
  mongodb_client = request.app.state.mongodb_client
  await mongodb_client.admin.command("ping")

async def ping_qdrant(request: Request):
  qdrant_client = request.app.state.qdrant_client
  await qdrant_client.get_collections()


@router.get("/health")
async def health_check() -> dict[str, str]:
  return {
    "status": "ok",
    "message": "FinanceMate AI API is running"
  }

@router.get("/health/ready")
async def readiness_check(request: Request):
    checks = {}

    try:
        await ping_mongodb(request)
        checks["mongodb"] = "ok"
    except Exception:
        logger.exception("MongoDB readiness check failed")
        checks["mongodb"] = "unavailable"

    try:
        await ping_qdrant(request)
        checks["qdrant"] = "ok"
    except Exception:
        logger.exception("Qdrant readiness check failed")
        checks["qdrant"] = "unavailable"

    all_ready = all(
        value == "ok"
        for value in checks.values()
    )

    response = {
        "status": "ready" if all_ready else "not_ready",
        "checks": checks,
    }

    if not all_ready:
        return JSONResponse(
            status_code=503,
            content=response,
        )

    return response
