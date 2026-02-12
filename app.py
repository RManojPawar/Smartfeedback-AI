import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="AI Feedback System", layout="wide")

st.title("🤖 Intelligent User Feedback Dashboard")

# Tabs (animated navigation)
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "🎫 Tickets", "📈 Analytics"])

# Loading animation
with st.spinner("Loading AI-generated tickets..."):
    time.sleep(1)
    tickets = pd.read_csv("output/generated_tickets.csv")

with tab1:
    st.subheader("System Overview")
    st.success("AI pipeline executed successfully ✅")

with tab2:
    st.subheader("Generated Tickets")
    st.dataframe(tickets)

    with st.expander("ℹ️ What does this mean?"):
        st.write("Tickets are automatically created by AI based on user feedback.")

with tab3:
    st.subheader("Category Statistics")
    st.bar_chart(tickets["category"].value_counts())

    st.subheader("Confidence Distribution")
    st.line_chart(tickets["confidence"])
