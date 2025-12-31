import yaml
from sqlalchemy.orm import Session
from storage.models import BehaviorProfile, Alert
from analyzer.sequence_analyzer import SequenceAnalyzer
from explainer.intent_engine import IntentEngine

class AnomalyDetector:
    """
    VSMK Anomaly Detector: Core logic for flagging abuse.
    """
    def __init__(self, db: Session):
        self.db = db
        self.seq_analyzer = SequenceAnalyzer(db)
        self.intent_engine = IntentEngine()
        self.rules = self._load_rules()

    def _load_rules(self):
        try:
            with open("rules/logic_abuse_rules.yaml", "r") as f:
                data = yaml.safe_load(f)
                return data.get("rules", [])
        except Exception:
            return []

    def check_token(self, token: str):
        if token == "ANONYMOUS":
            return

        profile = self.db.query(BehaviorProfile).filter(BehaviorProfile.token == token).first()
        if not profile:
            return

        sequence = self.seq_analyzer.get_recent_sequence(token)
        
        detected_issues = []

        # 1. Rule-Based Checks (from YAML)
        for rule in self.rules:
            if rule['id'] == "SCRAPING_DETECTED":
                if (profile.read_write_ratio > rule['thresholds']['read_ratio_min'] and 
                    profile.avg_request_interval < (1.0 / rule['thresholds']['request_rate_min'])):
                    detected_issues.append(rule)

        # 2. Heuristic Checks
        if self.seq_analyzer.detect_loop(sequence):
            detected_issues.append({
                "id": "AUTOMATED_LOOP",
                "severity": "MEDIUM",
                "description": "Repetitive programmatic sequence detected."
            })
        
        # 3. Calculate Risk Score
        risk_score = 0.0
        for issue in detected_issues:
            severity = issue.get("severity", "LOW")
            if severity == "CRITICAL": risk_score += 90
            elif severity == "HIGH": risk_score += 60
            elif severity == "MEDIUM": risk_score += 30
            else: risk_score += 10
        
        # Cap score
        risk_score = min(100.0, risk_score)
        profile.risk_score = risk_score
        self.db.commit()

        # Generate Alert if Risk is High
        if risk_score > 50:
            self._raise_alert(token, risk_score, detected_issues)

    def _raise_alert(self, token, score, issues):
        # Avoid duplicate alerts for the same token in short time window? 
        # For simplicity, we just log.
        
        explanation = self.intent_engine.explain_intent(issues, score)
        
        alert = Alert(
            token=token,
            severity="HIGH" if score > 80 else "MEDIUM",
            alert_type="ABUSE_DETECTED",
            description=f"VSMK Shield detected anomalous behavior. Risk Score: {score}",
            intent_explanation=explanation
        )
        self.db.add(alert)
        self.db.commit()
