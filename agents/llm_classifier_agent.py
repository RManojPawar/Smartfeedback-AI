class LLMFeedbackClassifierAgent:
    def classify(self, text):
        text_lower = text.lower()

        if "crash" in text_lower or "login" in text_lower:
            return {
                "category": "Bug",
                "priority": "Critical",
                "confidence": 0.90
            }
        elif "add" in text_lower or "feature" in text_lower:
            return {
                "category": "Feature Request",
                "priority": "Medium",
                "confidence": 0.85
            }
        elif "amazing" in text_lower or "love" in text_lower:
            return {
                "category": "Praise",
                "priority": "Low",
                "confidence": 0.88
            }
        else:
            return {
                "category": "Complaint",
                "priority": "Low",
                "confidence": 0.75
            }
