from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME
)

app.include_router(health_router)

print("Supply Chain Risk Intelligence Platform initialized.")

@app.get("/")
def root():
    return {
        "message": "Supply Chain Risk Intelligence Platform"
    }