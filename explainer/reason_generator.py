import random

class ReasonGenerator:
    """
    VSMK Reason Generator: Uses templates to generate plain English explanations.
    """
    
    def generate_narrative(self, intent: str, score: float, details: list) -> str:
        intro = [
            f"VSMK analysis indicates a likely intent of {intent}.",
            f"Based on behavioral patterns, this user appears to be attempting {intent}.",
            f"Security heuristics flagged this activity as {intent}."
        ]
        
        detail_text = " ".join(details)
        
        confidence = "High" if score > 80 else "Moderate"
        
        conclusion = f" The system confidence is {confidence} (Score: {score})."
        
        narrative = f"{random.choice(intro)} Specifically, we observed: {detail_text}{conclusion}"
        
        return narrative
