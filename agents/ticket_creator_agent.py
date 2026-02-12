class TicketCreatorAgent:
    def create_ticket(self, source_id, text, category, priority, confidence):
        return {
            "source_id": source_id,
            "title": text[:60],
            "category": category,
            "priority": priority,
            "confidence": confidence,
            "status": "Open"
        }
