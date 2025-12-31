from sqlalchemy.orm import Session
from storage.models import TrafficLog, BehaviorProfile
from sqlalchemy import func
from datetime import datetime, timedelta

class BehaviorProfiler:
    """
    VSMK Behavior Profiler: Aggregates metrics for each token.
    """
    def __init__(self, db: Session):
        self.db = db

    def update_profile(self, token: str):
        if token == "ANONYMOUS":
            return None

        # Fetch recent logs (last 1 hour for real-time profiling)
        cutoff_time = datetime.utcnow() - timedelta(hours=1)
        logs = self.db.query(TrafficLog).filter(
            TrafficLog.token == token,
            TrafficLog.timestamp >= cutoff_time
        ).all()

        if not logs:
            return

        total_requests = len(logs)
        
        # Calculate Read/Write Ratio
        reads = sum(1 for log in logs if log.method in ["GET", "HEAD", "OPTIONS"])
        rw_ratio = reads / total_requests if total_requests > 0 else 0

        # Calculate Avg Interval
        timestamps = sorted([log.timestamp for log in logs])
        intervals = []
        for i in range(1, len(timestamps)):
            diff = (timestamps[i] - timestamps[i-1]).total_seconds()
            intervals.append(diff)
        
        avg_interval = sum(intervals) / len(intervals) if intervals else 0.0

        # Calculate Endpoint Entropy (Variety)
        unique_endpoints = set(log.endpoint for log in logs)
        entropy = len(unique_endpoints) / total_requests if total_requests > 0 else 0

        # Update or Create Profile
        profile = self.db.query(BehaviorProfile).filter(BehaviorProfile.token == token).first()
        if not profile:
            profile = BehaviorProfile(token=token)
            self.db.add(profile)
        
        profile.total_requests = total_requests
        profile.avg_request_interval = avg_interval
        profile.read_write_ratio = rw_ratio
        profile.endpoint_entropy = entropy
        profile.last_updated = datetime.utcnow()

        self.db.commit()
        return profile
