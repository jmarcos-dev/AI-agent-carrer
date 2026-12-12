from fastapi import FastAPI
from datetime import datetime, timezone
app = FastAPI(
    title="Career Agent",
    description="Local AI-powerd International Career Assistant",
    version="0.1.0"
) 

@app.get("/")
def root():
    return{
        "application": "Career Agent",
        "version": "0.1.0",
        "status": "online"
    }

@app.get("/health")
def health():
    return{
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/api/v1/system")
def system_info():
    return{
        "name": "Career Agent",
        "environment": "development",
        "ai_engine":"not_configured",
        "database":"not_configured",
    }