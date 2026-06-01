from fastapi import FastAPI

app = FastAPI(
    title="DebugDesk AI API",
    description="Technical support and debugging platform powered by AI.",
    version="0.1.0",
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