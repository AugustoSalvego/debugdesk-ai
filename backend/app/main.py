from fastapi import FastAPI

from app.api.ticket_router import router as ticket_router
from app.api.comment_router import router as comment_router
from app.core.database import Base, engine
from app.models import comment, ticket

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DebugDesk AI API",
    description="Technical support and debugging platform powered by AI.",
    version="0.2.0",
)


@app.get("/")
def root():
    return {
        "message": "DebugDesk AI API is running",
        "status": "ok",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


app.include_router(ticket_router)
app.include_router(comment_router)
