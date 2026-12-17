from dataclasses import asdict
from datetime import date

from fastapi import APIRouter, Depends, Query

from app.adapters.inbound.api.dependencies.cycle_stats_dependencies import get_cycle_stats_use_case
from app.adapters.inbound.api.dependencies.user_dependencies import get_current_user_id
from app.adapters.inbound.api.schemas.cycle_stats_schemas import CycleStatsResponse
from app.ports.inbound.get_cycle_stats_port import GetCycleStatsPort

router = APIRouter(prefix="/cycle-stats", tags=["cycle-stats"])


@router.get("", response_model=CycleStatsResponse)
async def get_cycle_stats(
    today: date = Query(description="The client's local date."),
    cycles: int | None = Query(
        default=None, ge=1, description="Use only the most recent cycles. Omit to use all."
    ),
    user_id: str = Depends(get_current_user_id),
    use_case: GetCycleStatsPort = Depends(get_cycle_stats_use_case),
) -> CycleStatsResponse:
    stats = await use_case.execute(user_id, today, cycles)
    return CycleStatsResponse(**asdict(stats))
