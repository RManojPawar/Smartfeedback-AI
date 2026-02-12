from agents.csv_reader_agent import CSVReaderAgent
from agents.llm_classifier_agent import LLMFeedbackClassifierAgent
from agents.ticket_creator_agent import TicketCreatorAgent
from agents.quality_agent import QualityCriticAgent
import pandas as pd

reader = CSVReaderAgent()
classifier = LLMFeedbackClassifierAgent()
creator = TicketCreatorAgent()
critic = QualityCriticAgent()

tickets = []

# ---------- PROCESS APP STORE REVIEWS ----------
reviews = reader.read_reviews()

for _, row in reviews.iterrows():
    result = classifier.classify(row["review_text"])

    ticket = creator.create_ticket(
        row["review_id"],
        row["review_text"],
        result["category"],
        result["priority"],
        result["confidence"]
    )

    ticket["source_type"] = "App Review"
    ticket = critic.review(ticket)
    tickets.append(ticket)

# ---------- PROCESS SUPPORT EMAILS ----------
emails = reader.read_support_emails()

for _, row in emails.iterrows():
    combined_text = f"{row['subject']} - {row['body']}"

    result = classifier.classify(combined_text)

    ticket = creator.create_ticket(
        row["email_id"],
        combined_text,
        result["category"],
        result["priority"],
        result["confidence"]
    )

    ticket["source_type"] = "Support Email"
    ticket = critic.review(ticket)
    tickets.append(ticket)

# ---------- SAVE OUTPUT ----------
pd.DataFrame(tickets).to_csv("output/generated_tickets.csv", index=False)

print("Tickets generated successfully from reviews and emails")
