from sqlalchemy.orm import Session
from storage.models import TrafficLog
from typing import List

class SequenceAnalyzer:
    """
    VSMK Sequence Analyzer: Identifies patterns in API call sequences.
    """
    def __init__(self, db: Session):
        self.db = db

    def get_recent_sequence(self, token: str, limit: int = 10) -> List[str]:
        logs = self.db.query(TrafficLog).filter(TrafficLog.token == token)\
            .order_by(TrafficLog.timestamp.desc())\
            .limit(limit).all()
        
        # Return mostly Method + Endpoint
        # Reverse to get chronological order
        return [f"{log.method} {log.endpoint}" for log in reversed(logs)]

    def detect_loop(self, sequence: List[str]) -> bool:
        """
        Detects simple repetitive loops like A -> B -> A -> B.
        """
        if len(sequence) < 4:
            return False
        
        # Simple heuristic: repeated bigrams
        bigrams = [sequence[i] + sequence[i+1] for i in range(len(sequence)-1)]
        if len(set(bigrams)) < len(bigrams) * 0.5:
             # High repetition
             return True
        return False
