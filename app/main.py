from fastapi import FastAPI

from app.config.constants import APP_NAME, APP_VERSION, API_PREFIX
from app.config.settings import get_settings
from app.adapters.inbound.api.controllers import health_controller


settings = get_settings()

app = FastAPI(title=APP_NAME, version=APP_VERSION)

app.include_router(health_controller.router, prefix=API_PREFIX)
