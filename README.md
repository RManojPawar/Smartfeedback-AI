# SmartFeedback AI

SmartFeedback AI is an Agentic AI-based system that automatically analyzes user feedback from app store reviews and support emails, classifies them into meaningful categories, and generates structured engineering tickets through an interactive web dashboard.

# Problem Statement

Modern applications receive daily feedback from multiple channels such as:

- Google Play reviews  
- App Store reviews  
- Customer support emails  

Manually reading and converting this feedback into tickets is slow, inconsistent, and inefficient.

SmartFeedback AI solves this by automating the entire process.

# Key Features

- Multi-source feedback processing (Reviews + Emails)
- Automatic classification:
  - Bug  
  - Feature Request  
  - Praise  
  - Complaint  
  - Spam  
- Priority assignment (Critical / High / Medium / Low)
- Confidence scoring
- Structured ticket generation (CSV output)
- Interactive Streamlit dashboard
- Human-review fallback logic (offline support)

# Project Architecture

The system follows a multi-agent design:

- CSV Reader Agent → Reads feedback data  
- Classifier Agent → Categorizes and assigns priority  
- Ticket Creator Agent → Generates structured tickets  
- Quality Critic Agent → Reviews AI output  

All generated tickets are stored in:

output/generated_tickets.csv


# Project Structure
   agentic-feedback-system/
│
├── data/
│ ├── app_store_reviews.csv
│ ├── support_emails.csv
│
├── agents/
│ ├── csv_reader_agent.py
│ ├── llm_classifier_agent.py
│ ├── ticket_creator_agent.py
│ └── quality_agent.py
│
├── output/
│ └── generated_tickets.csv
│
├── main.py
├── app.py
└── README.md

# How to Run the Project
   1.Activate Virtual Environment
        venv\Scripts\activate

   2.Generate Tickets
        python main.py

   3.Run Dashboard
        streamlit run app.py
    
    Open in browser:

        http://localhost:8501


