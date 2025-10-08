# ✅ CORRECT ABSOLUTE IMPORT
from ..domain.models import  TokenResponse
from fastapi import Header,HTTPException,status
from typing import Annotated


def issue_access_token(username: str) ->  tuple[str, int]:
    return ("Dummy text",300)


async def require_a_bearer_token(authorization: Annotated[str|None, Header()]=None
                                 ) -> str:
    if authorization is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization scheme. Must be 'Bearer <token>'.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return "validated_user_id" 
