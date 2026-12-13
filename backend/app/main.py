
from fastapi import FastAPI

app = FastAPI(
    title="MerkatoOS API",
    description="Backend API for the MerkatoOS business management system",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MerkatoOS API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
