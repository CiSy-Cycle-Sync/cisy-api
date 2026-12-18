from fastapi import FastAPI

from app.config.constants import APP_NAME, APP_VERSION, API_PREFIX
from app.adapters.inbound.api.controllers import (
    cycle_stats_controller,
    health_controller,
    period_days_controller,
    users_controller
)



app = FastAPI(title=APP_NAME, version=APP_VERSION)

app.include_router(health_controller.router, prefix=API_PREFIX)
app.include_router(period_days_controller.router, prefix=API_PREFIX)
app.include_router(users_controller.router, prefix=API_PREFIX)
app.include_router(cycle_stats_controller.router, prefix=API_PREFIX)
