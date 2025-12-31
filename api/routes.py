from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from storage.database import get_db
from storage.models import TrafficLog, BehaviorProfile, Alert
from api.schemas import RequestSimulation, TokenAnalysisResponse, AlertSchema
from typing import List

router = APIRouter()

@router.get("/")
async def root():
    return {"message": "VSMK API Abuse Shield is Active", "status": "Protected"}

@router.post("/simulate/request")
async def simulate_traffic(sim: RequestSimulation, request: Request, db: Session = Depends(get_db)):
    """
    Injects a fake request into the system to test detection logic.
    Actual logging happens in middleware, so we just return dummy success.
    The middleware will pick up the 'token' from headers/query.
    """
    # This endpoint just acts as a target for the simulation scripts
    # The meaningful work is done by the middleware observing this request
    return {"status": "logged", "simulated_endpoint": sim.endpoint}

@router.get("/analysis/token/{token}", response_model=TokenAnalysisResponse)
async def analyze_token(token: str, db: Session = Depends(get_db)):
    profile = db.query(BehaviorProfile).filter(BehaviorProfile.token == token).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Token not found")
    
    # Get latest alert for explanation
    last_alert = db.query(Alert).filter(Alert.token == token).order_by(Alert.timestamp.desc()).first()
    
    explanation = last_alert.intent_explanation if last_alert else "No anomalies detected yet."
    intent = "Normal"
    if profile.risk_score > 50:
        intent = "Suspicious"
    if profile.risk_score > 80:
        intent = "Malicious"

    return TokenAnalysisResponse(
        token=profile.token,
        risk_score=profile.risk_score,
        total_requests=profile.total_requests,
        intent=intent,
        explanation=explanation
    )

@router.get("/alerts/high-risk", response_model=List[AlertSchema])
async def get_high_risk_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).filter(Alert.severity.in_(["HIGH", "CRITICAL"])).order_by(Alert.timestamp.desc()).limit(20).all()
    return alerts

@router.get("/dashboard-data")
async def dashboard_data(db: Session = Depends(get_db)):
    """Data for the HTML dashboard"""
    recent_alerts = db.query(Alert).order_by(Alert.timestamp.desc()).limit(10).all()
    top_risky_tokens = db.query(BehaviorProfile).order_by(BehaviorProfile.risk_score.desc()).limit(5).all()
    
    return {
        "alerts": recent_alerts,
        "risky_tokens": top_risky_tokens
    }
