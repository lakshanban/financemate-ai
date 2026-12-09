from fastapi import Depends
from fastapi.testclient import TestClient

from app.integrations.mongodb.dependencies import get_database
from app.main import app


@app.get("/test/database", include_in_schema=False)
async def database_dependency_endpoint(database=Depends(get_database)):
  return {
    "database_connected": database is not None,
    "database_name": database.name,
  }

def test_database_dependency():
  with TestClient(app) as client:
    response = client.get("/test/database")

    assert response.status_code == 200
    assert response.json()["database_connected"] is True
    assert response.json()["database_name"] == "financemate"
