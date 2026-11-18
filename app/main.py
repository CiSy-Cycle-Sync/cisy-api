from fastapi import FastAPI

from app.adapters.inbound.api.controllers import name_controller

app = FastAPI(title="CiSy API", version="0.1.0") # TODO: get version of config

app.include_router(name_controller.router, prefix="/api/v1")
