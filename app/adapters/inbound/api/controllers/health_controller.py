from fastapi import APIRouter, Depends, HTTPException

from app.adapters.inbound.api.dependencies.health_dependencies import get_check_health_use_case
from app.adapters.inbound.api.schemas.health_schemas import (
    DatabaseHealthResponse,
    HealthResponse,
)
from app.ports.inbound.check_health_port import CheckHealthPort

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@router.get("/health/db", response_model=DatabaseHealthResponse)
async def health_db(
    use_case: CheckHealthPort = Depends(get_check_health_use_case),
) -> DatabaseHealthResponse:
    result = await use_case.execute()
    if not result.database_reachable:
        raise HTTPException(status_code=503, detail="Database unreachable")
    return DatabaseHealthResponse(status="ok", database = "ok")