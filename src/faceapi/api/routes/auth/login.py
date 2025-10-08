from fastapi import APIRouter
# ✅ CORRECT ABSOLUTE IMPORT
from faceapi.domain.models import LoginRequest, TokenResponse
from faceapi.services.auth import issue_access_token



router = APIRouter()

@router.post("/login")
def login_user(credentials : LoginRequest):
        token, expires_in = issue_access_token(credentials.username)
        return TokenResponse(access_token=token, expires_in=expires_in)
