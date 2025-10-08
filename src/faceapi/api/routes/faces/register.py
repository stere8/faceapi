from fastapi import APIRouter,Depends
from typing import Annotated
from faceapi.services.auth import require_a_bearer_token
from pydantic import BaseModel
import uuid
import datetime
from faceapi.domain.in_memory_db import STORE
import uuid
from datetime import datetime, timezone
from fastapi import HTTPException, status



router = APIRouter()

class RegisterFaceModel(BaseModel):
    name:str
    image_b64 : str


class VerifyFaceModel(BaseModel):
    image_b64 : str



@router.post("/register")
def save_face(current_user: Annotated[str,Depends(require_a_bearer_token)],
              register_face_model: RegisterFaceModel
            ):
    if not register_face_model.name or not register_face_model.image_b64:
        raise Exception
    new_id = uuid.uuid4()
    created_at = datetime.now(timezone.utc).isoformat()
    STORE[new_id] = {
    "name": register_face_model.name,
    "image_b64": register_face_model.image_b64,
    "created_at": created_at,
}
    return {
        "id": new_id,
        "name": register_face_model.name,
        "created_at": created_at
    }


@router.post("/verify")
def verify_face(current_user: Annotated[str,Depends(require_a_bearer_token)],
              register_face_model: VerifyFaceModel
            ):
    if not register_face_model.image_b64:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="name and image_b64 required")

    
    if not STORE:
        return {"matches": []}

    face_id, rec = next(iter(STORE.items()))
    return {
        "matches": [
        {"id": face_id, "name": rec["name"], "score": 0.90}
  ]
}


