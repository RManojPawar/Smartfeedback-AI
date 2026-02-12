class QualityCriticAgent:
    def review(self, ticket):
        if ticket["confidence"] < 0.6:
            ticket["status"] = "Needs Review"
        return ticket
