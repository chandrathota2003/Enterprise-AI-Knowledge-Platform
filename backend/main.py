from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings

from backend.routers.upload import (
    router as upload_router
)

from backend.routers.query import (
    router as query_router
)

from backend.database.db import (
    Base,
    engine
)

from backend.database import models

from backend.routers.documents import (
    router as document_router
)

from backend.routers.analytics import (
    router as analytics_router
)

from backend.routers.comparison import (
    router as comparison_router
)

from backend.routers.insights import (
    router as insights_router
)

from backend.routers.assistant import (
    router as assistant_router
)

Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://enterprise-ai-knowledge-platform-delta.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(
    query_router,
    prefix="/api"
)

app.include_router(
    upload_router,
    prefix="/api"
)

app.include_router(
    document_router,
    prefix="/api"
)

app.include_router(
    analytics_router,
    prefix="/api"
)

app.include_router(
    comparison_router,
    prefix="/api"
)

app.include_router(
    insights_router,
    prefix="/api"
)

app.include_router(
    assistant_router,
    prefix="/api"
)

@app.get("/")
def root():

    return {
        "message": settings.APP_NAME,
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }