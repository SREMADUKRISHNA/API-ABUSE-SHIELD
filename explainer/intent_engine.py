from explainer.reason_generator import ReasonGenerator

class IntentEngine:
    """
    VSMK Intent Engine: Derives high-level intent from technical signals.
    """
    def __init__(self):
        self.generator = ReasonGenerator()

    def explain_intent(self, issues: list, risk_score: float) -> str:
        """
        Converts a list of detection issues into a human-readable narrative.
        """
        if not issues:
            return "Normal behavior detected."

        primary_issue = issues[0] # Simplification: take the most significant one
        
        intent_map = {
            "SCRAPING_DETECTED": "DATA EXTRACTION",
            "TOKEN_SHARING": "UNAUTHORIZED ACCESS SHARING",
            "INVENTORY_HOARDING": "RESOURCE DEPLETION",
            "AUTOMATED_LOOP": "BOT AUTOMATION"
        }

        intent = intent_map.get(primary_issue.get('id'), "SUSPICIOUS ACTIVITY")
        
        technical_details = [issue.get('description') for issue in issues]
        
        return self.generator.generate_narrative(intent, risk_score, technical_details)
