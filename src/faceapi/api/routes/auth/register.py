from fastapi import APIRouter
from pydantic import BaseModel


class RegisterModel(BaseModel):
    username:str
    password: str


router = APIRouter()


@router.post("/register")
def register_user(credentials : RegisterModel):
        return {"message": f"User {credentials.username} registered in successfully", "token": "jwt-token-example"}
