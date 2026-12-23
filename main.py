
from fastapi import FastAPI

app = FastAPI(
    title="BI - Bhartiya Intelligence",
    description="Indian AI Knowledge and Fact Checking Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "BI - Bhartiya Intelligence",
        "status": "Running",
        "message": "Welcome to Bhartiya Intelligence!"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
