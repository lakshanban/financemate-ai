from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

router = APIRouter()

async def ping_mongodb(request: Request):
  mongodb_client = request.app.state.mongodb_client
  await mongodb_client.admin.command("ping")


@router.get("/health")
async def health_check() -> dict[str, str]:
  return {
    "status": "ok",
    "message": "FinanceMate AI API is running"
  }

@router.get("/health/ready")
async def readiness_check(request: Request) -> dict[str, str]:

  try: 
    await ping_mongodb(request)

    return {
    "status": "ready",
    "message": "FinanceMate AI API is ready"
    }

  except Exception:
    return JSONResponse(
      status_code=503,
      content={
        "status": "not_ready",
        "checks": {
          "mongodb": "unavailable"
        }
      }
    )
