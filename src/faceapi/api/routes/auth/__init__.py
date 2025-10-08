from fastapi import APIRouter
from .login import router as login_router
from .register import router as register_router
from .refresh import router as refresh_router
from .me import router as me_router


auth_router = APIRouter(
    prefix="/auth"
)

auth_router.include_router(login_router)
auth_router.include_router(register_router)
auth_router.include_router(refresh_router)
auth_router.include_router(me_router)


__all__ = ["auth_router"]