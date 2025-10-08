from fastapi import APIRouter,Depends
from typing import Annotated
from faceapi.services.auth import require_a_bearer_token


router = APIRouter()


@router.get("/me")
def something(current_user: Annotated[str,Depends(require_a_bearer_token)]
              ):
    return {
        "message": "Access granted.",
        "user_context": current_user
    }