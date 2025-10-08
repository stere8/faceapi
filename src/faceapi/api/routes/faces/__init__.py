from fastapi import APIRouter
from .register import router as register_router


faces_router = APIRouter(
    prefix="/faces"
)

faces_router.include_router(register_router)


__all__ = ["faces_router"]