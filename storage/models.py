from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from storage.database import Base

class TrafficLog(Base):
    __tablename__ = "traffic_logs"

    id = Column(Integer, primary_key=True, index=True)
    endpoint = Column(String, index=True)
    method = Column(String)
    token = Column(String, index=True)
    ip_address = Column(String)
    status_code = Column(Integer)
    response_time = Column(Float)  # in seconds
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    payload_size = Column(Integer)

class BehaviorProfile(Base):
    __tablename__ = "behavior_profiles"

    token = Column(String, primary_key=True, index=True)
    total_requests = Column(Integer, default=0)
    avg_request_interval = Column(Float, default=0.0)
    read_write_ratio = Column(Float, default=0.0)
    endpoint_entropy = Column(Float, default=0.0)  # Diversity of endpoints
    last_updated = Column(DateTime(timezone=True), onupdate=func.now())
    risk_score = Column(Float, default=0.0)

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    token = Column(String, index=True)
    severity = Column(String)  # LOW, MEDIUM, HIGH, CRITICAL
    alert_type = Column(String)
    description = Column(String) # "VSMK-System: ..."
    intent_explanation = Column(String)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    is_resolved = Column(Boolean, default=False)
