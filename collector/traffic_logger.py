from sqlalchemy.orm import Session
from storage.models import TrafficLog
from collector.normalizer import Normalizer

class TrafficLogger:
    """
    VSMK Traffic Logger: Handles persistence of API traffic.
    """
    def __init__(self, db: Session):
        self.db = db

    def log_request(self, request_data: dict):
        """
        Logs a single API request to the database.
        """
        normalized_path = Normalizer.normalize_path(request_data.get("path", ""))
        
        log_entry = TrafficLog(
            endpoint=normalized_path,
            method=request_data.get("method"),
            token=request_data.get("token", "ANONYMOUS"),
            ip_address=request_data.get("ip"),
            status_code=request_data.get("status_code"),
            response_time=request_data.get("duration", 0),
            payload_size=request_data.get("size", 0)
        )
        
        self.db.add(log_entry)
        self.db.commit()
        self.db.refresh(log_entry)
        return log_entry
