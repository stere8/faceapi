from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime, timedelta
from faceapi.domain.models import LoginRequest, TokenResponse

router = APIRouter()

class RefreshRequest(BaseModel):
    refresh_token: str



@router.post("/refresh", response_model=TokenResponse)
def refresh_token(data: RefreshRequest):
    if not data.refresh_token:
        raise HTTPException(status_code=400, detail="Missing refresh_token")

    # fake token generation for MVP
    new_token = f"dummy_refresh_{int(datetime.utcnow().timestamp())}"
    return TokenResponse(
        access_token=new_token,
        expires_in=300
    )
