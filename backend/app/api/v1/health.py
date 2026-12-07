from fastapi import APIRounter

router = APIRounter()

@router.get("/health")
async def health_check() -> dict[str, str]:
  return {
    "status": "ok",
    "message": "FinanceMate AI API is running"
  }

@router.get("/health/ready")
async def readiness_check() -> dict[str, str]:
  return {
    "status": "ready",
    "message": "FinanceMate AI API is ready"
  }
