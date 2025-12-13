import streamlit as st
from google import genai
from google.genai import types
import plotly.express as px
import json


from app.data.incidents import get_all_incidents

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

st.title(":rainbow[Cyber Incidents Analytics]")

incidents = get_all_incidents()

severity_count = incidents["severity"].value_counts()

col1, col2 = st.columns(2)

with col1:
    st.metric(label = "Total No. of Incidents", value = int(severity_count.sum()))

with col1:
    st.metric(label = "Low Severity", value = int(severity_count.get("Low", 0)))

with col1:
    st.metric(label = "Medium Severity", value = int(severity_count.get("Medium", 0)))

with col1:
    st.metric(label = "High Severity", value = int(severity_count.get("High", 0)))

# AI Analysis of the Chart
with col2:
    incidents_count = incidents["incident_type"].value_counts().reset_index()
    incidents_count.columns = ["Incident Type", "Count"]

    fig = px.bar(incidents_count, x = "Incident Type", y = "Count", text = "Count", title = "Incident Types vs Count")

    fig.update_traces(textposition = "outside")

    incidents_chart = st.plotly_chart(fig)


    chart_data = incidents.to_dict(orient = "records")
    chart_data_json = json.dumps(chart_data)
    
    if st.button("Analyze Chart with AI"):
        with st.spinner("Analyzing..."):
            prompt = f"""Analyze the given data and tell me:
                1. What is the Incident Type that occurs the most?
                2. What is the Incident Type that occurs the least?
                3. How can we generally prevent all the incidents mentioned in the graph?
                Ensure that your response is not more than 5 sentences. Output your answer as a clean sentences.
        
        {chart_data_json}"""

        # Send to Gemini
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You are a Cybersecurity Expert Assistant. Analyze incidents, threats and provide technical guidance."),
            contents={"role" : "user", "parts" : [{"text" : prompt}]}
        )

        # Output the Analysis

        st.subheader("Here is what AI had to say...")
        container = st.empty()
        full_reply = ""
        for chunk in response:
            full_reply += chunk.text
            container.markdown(full_reply)
            
# AI Analysis of Individual Incidents

incident_options = st.selectbox("Select an Incident to Analyze: ",
                                incidents.index,
                                format_func=lambda i : f"{incidents.loc[i, 'id']} : {incidents.loc[i, 'incident_type']} : {incidents.loc[i, 'severity']} : {incidents.loc[i, 'status']} : {incidents.loc[i, 'description']}"
                                    )

incident_to_analyze = incidents.loc[incident_options]


       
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

        prompt = f"""{incident_to_analyze}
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
                system_instruction="You are a Cyber Incidents Expert. You provide info about incidents"),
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

        