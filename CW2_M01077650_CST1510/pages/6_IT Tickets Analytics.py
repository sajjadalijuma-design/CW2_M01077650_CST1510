from pathlib import Path
import streamlit as st
from google import genai
from google.genai import types
import plotly.express as px
import json


from app.data.tickets import get_all_it_tickets

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Check if user is logged in
if not st.session_state.logged_in:
    st.error("You must be logged in to view this page")
    
    if st.button("Go to login"):
        st.switch_page("Home.py")

    st.stop()

with st.sidebar:
    if st.button("Logout", type = "primary"):
        st.session_state.logged_in = False
        st.rerun()

st.title(":rainbow[IT Tickets Analytics]")

it_tickets = get_all_it_tickets()

severity_count = it_tickets["status"].value_counts()

col1, col2 = st.columns(2)

with col1:
    st.metric(label = "Total No. of IT Tickets", value = int(severity_count.sum()))

with col1:
    st.metric(label = "Tickets with Status 'Open'", value = int(severity_count.get("Open", 0)))

with col1:
    st.metric(label = "Tickets with Status 'In Progress'", value = int(severity_count.get("In Progress", 0)))

with col1:
    st.metric(label = "Tickets with Status 'Resolved'", value = int(severity_count.get("Resolved", 0)))

with col1:
    st.metric(label = "Tickets with Status 'Closed'", value = int(severity_count.get("Closed", 0)))   

# AI Analysis of Chart
with col2:
    it_tickets_count = it_tickets["status"].value_counts().reset_index()
    it_tickets_count.columns = ["Status", "Count"]

    fig = px.bar(it_tickets_count, x = "Status", y = "Count", text = "Count", title = "IT Ticket Status vs Count")

    fig.update_traces(textposition = "outside")

    st.plotly_chart(fig)

    chart_data = it_tickets.to_dict(orient = "records")
    chart_data_json = json.dumps(chart_data)
    
    if st.button("Analyze Chart with AI"):
        with st.spinner("Analyzing..."):
            prompt = f"""Analyze this bar chart and tell me which status among 'open' and 'in progress' occurs the most and who is it assigned to according to the assigned-to column from the data
            Ensure that your response is not more than 5 sentences. Output your answer as a clean sentences.
        
        {chart_data_json}"""

        # Send to Gemini
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You are someone who analyzes IT Tickets"),
            contents={"role" : "user", "parts" : [{"text" : prompt}]}
        )

        # Output the Analysis

        st.subheader("Here is what AI had to say...")
        container = st.empty()
        full_reply = ""
        for chunk in response:
            full_reply += chunk.text
            container.markdown(full_reply)


# AI Analysis of Individual IT Tickets

it_tickets_options = st.selectbox("Select an IT Ticket to Analyze: ",
                                it_tickets.index,
                                format_func=lambda i : f"{it_tickets.loc[i, 'id']} : {it_tickets.loc[i, 'priority']} : {it_tickets.loc[i, 'status']} : {it_tickets.loc[i, 'description']} : {it_tickets.loc[i, 'created_date']} : {it_tickets.loc[i, 'resolution_time']} : {it_tickets.loc[i, 'assigned_to']} : {it_tickets.loc[i, 'created_at']}"
                                    )

it_ticket_to_analyze = it_tickets.loc[it_tickets_options]


       
# Initialising session state
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for message in st.session_state.messages:
    if message["role"] == "model":
        role = "assistant"
    else:
        role = message["role"]
    with st.chat_message(role):
        st.markdown(message["parts"][0]["text"])

# User input
user_question = st.chat_input("Ask any question about the chosen incident...")

if user_question:
    with st.spinner("Analyzing..."): 

        prompt = f"""{it_ticket_to_analyze}
        Analyze this Cyber Incident Information and tell me:
        {user_question}
        """

        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "parts": [{"text": prompt}]
        })

        # Send to Gemini
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You analyze IT Tickets Info"),
            contents=st.session_state.messages
        )

        # Output the Analysis

        container = st.empty()
        full_reply = ""
        for chunk in response:
            full_reply += chunk.text    
            container.markdown(full_reply)

        # Save assistant message
        st.session_state.messages.append({"role": "model", "parts": [{"text": full_reply}]})