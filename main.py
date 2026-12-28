
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="BI - Bhartiya Intelligence",
    description="Indian AI Knowledge and Fact Checking Platform",
    version="1.0.0"
)

class FactCheckRequest(BaseModel):
    claim: str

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

@app.post("/fact-check")
def fact_check(request: FactCheckRequest):
    return {
        "project": "Bhartiya Intelligence",
        "claim": request.claim,
        "status": "received",
        "message": "Your claim has been received for fact checking."
    }
