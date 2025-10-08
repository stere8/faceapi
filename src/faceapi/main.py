from fastapi import FastAPI

from .api.routes.health import router as health_router
from .api.routes.auth import auth_router 
from .api.routes.faces import faces_router 

app = FastAPI(
    title="Face api with fast api",
    description="Some louzy description"
)

app.include_router(health_router,prefix="/api")
app.include_router(auth_router,prefix="/api")
app.include_router(faces_router,prefix="/api")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Visit /docs for API documentation."}