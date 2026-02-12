import pandas as pd

class CSVReaderAgent:

    def read_reviews(self):
        return pd.read_csv("data/app_store_reviews.csv")

    def read_support_emails(self):
        return pd.read_csv("data/support_emails.csv")
