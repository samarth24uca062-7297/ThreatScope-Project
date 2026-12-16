from fastapi import FastAPI

app = FastAPI(
    title="ThreatScope",
    description="Honeypot Analytics and Behavioral Risk Assessment System",
    version="0.1.0"
)


@app.get("/")
def home(): 
    return {
        "project": "ThreatScope",
        "status": "Running",
        "version": "0.1.0"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ThreatScope Backend"
    }