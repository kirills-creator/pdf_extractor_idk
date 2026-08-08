from fastapi import FastAPI
import uvicorn
from src.routers import router
from src.config import settings

app = FastAPI(title=settings.api_title, version=settings.api_version)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
