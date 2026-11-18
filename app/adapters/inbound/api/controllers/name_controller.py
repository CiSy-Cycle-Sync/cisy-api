from fastapi import APIRouter

router = APIRouter(tags=["name"])

@router.get("/name")
def name() -> dict[str, str]:
    return {"name": "damla"}
