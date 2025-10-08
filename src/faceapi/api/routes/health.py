from fastapi import APIRouter

router = APIRouter(
    prefix="/healthz"
)


@router.get("/")
def give_ok():
    return{"message":"ok"}