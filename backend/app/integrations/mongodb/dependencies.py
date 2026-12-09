from typing import Any

from fastapi import HTTPException, Request, status

def get_database(request: Request) -> Any:
  datatabase = getattr(request.app.state, "mongodb_database", None)

  if datatabase is None:
    raise HTTPException(
      status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
      detail="mongodb is not initialized"
    )

  return datatabase
