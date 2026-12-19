
from fastapi import FastAPI

app = FastAPI(
    title="MAYA AI Backend",
    description="Personal AI Assistant API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "assistant": "MAYA",
        "status": "online",
        "message": "Hello! MAYA is ready ❤️"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
  
