from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query

from app.adapters.inbound.api.dependencies.period_day_dependencies import (
    get_add_period_day_use_case,
    get_list_period_days_use_case,
    get_remove_period_day_use_case,
)
from app.adapters.inbound.api.dependencies.user_dependencies import get_current_user_id
from app.adapters.inbound.api.schemas.period_day_schemas import PeriodDayResponse
from app.domain.exceptions.date_range_exceptions import InvalidDateRangeError
from app.ports.inbound.add_period_day_port import AddPeriodDayPort
from app.ports.inbound.list_period_days_port import ListPeriodDaysPort
from app.ports.inbound.remove_period_day_port import RemovePeriodDayPort

router = APIRouter(prefix="/period-days", tags=["period-days"])


@router.get("", response_model=list[PeriodDayResponse])
async def list_period_days(
    start: date | None = Query(default=None, alias="from"),
    end: date | None = Query(default=None, alias="to"),
    user_id: str = Depends(get_current_user_id),
    use_case: ListPeriodDaysPort = Depends(get_list_period_days_use_case),
) -> list[PeriodDayResponse]:
    try:
        days = await use_case.execute(user_id, start, end)
    except InvalidDateRangeError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return [PeriodDayResponse(date=d.day) for d in days]


@router.put("/{day}", status_code=204)
async def add_period_day(
    day: date,
    user_id: str = Depends(get_current_user_id),
    use_case: AddPeriodDayPort = Depends(get_add_period_day_use_case),
) -> None:
    await use_case.execute(user_id, day)


@router.delete("/{day}", status_code=204)
async def remove_period_day(
    day: date,
    user_id: str = Depends(get_current_user_id),
    use_case: RemovePeriodDayPort = Depends(get_remove_period_day_use_case),
) -> None:
    await use_case.execute(user_id, day)
