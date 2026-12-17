from fastapi import Header, HTTPException

from app.config.constants import USER_ID_HEADER


# Placeholder until Clerk: later read the user from "Authorization: Bearer <token>".
def get_current_user_id(
    user_id: str | None = Header(default=None, alias=USER_ID_HEADER),
) -> str:
    if not user_id:
        raise HTTPException(status_code=401, detail=f"Missing {USER_ID_HEADER} header")
    return user_id
