from fastapi import FastAPI
from datetime import datetime
import os

app = FastAPI()

service_name = os.getenv("SERVICE_NAME", "FASTAPI Service")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

@app.get("/health")

def health(): 
    return { "status": "healthy"}

@app.get("/")
def read_root(): 
    return { 
        "service": service_name, 
        "environment": ENVIRONMENT, 
        "timestamp": datetime.utcnow().isoformat()
         }