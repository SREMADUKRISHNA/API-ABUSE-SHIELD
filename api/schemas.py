from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class RequestSimulation(BaseModel):
    token: str
    endpoint: str
    method: str = "GET"

class TokenAnalysisResponse(BaseModel):
    token: str
    risk_score: float
    total_requests: int
    intent: str
    explanation: str

class AlertSchema(BaseModel):
    id: int
    token: str
    severity: str
    alert_type: str
    description: str
    intent_explanation: str
    timestamp: datetime

    class Config:
        from_attributes = True
