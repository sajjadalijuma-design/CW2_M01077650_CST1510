import streamlit as st
from google import genai
from google.genai import types
import plotly.express as px
import json

from app.data.datasets import get_all_datasets_metadata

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

st.title(":rainbow[Datasets Metadata Analytics]")

datasets_metadata = get_all_datasets_metadata()

row_count = datasets_metadata["rows"].value_counts()

col1, col2 = st.columns(2)

with col1:
    st.metric(label = "No. of Datasets of Metadata", value = int(row_count.sum()))

with col1:
    st.metric(label = "Total Number of Rows of Data", value = int(datasets_metadata["rows"].sum())) 

# Ai Analysis of Chart
with col2:

    fig = px.bar(datasets_metadata, x = "dataset_name", y = "rows", text = "rows", title = "Datasets vs Row Counts")

    fig.update_traces(textposition = "outside")

    st.plotly_chart(fig)

    chart_data = datasets_metadata.to_dict(orient = "records")
    chart_data_json = json.dumps(chart_data)
    
    if st.button("Analyze Chart with AI"):
        with st.spinner("Analyzing..."):
            prompt = f"""Analyze the given data and tell me:
                1. What is the Dataset that has the most rows of data?
                2. What is the Dataset that has the least rows of data?
                3. Analyze the rows of data and recommend data governance and archiving policies?
                Ensure that your response is not more than 5 sentences. Output your answer as a clean sentences.
        
        {chart_data_json}"""

        # Send to Gemini
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You are a Metadata Expert. Analyze information about Metadata"),
            contents={"role" : "user", "parts" : [{"text" : prompt}]}
        )

        # Output the Analysis

        st.subheader("Here is what AI had to say...")
        container = st.empty()
        full_reply = ""
        for chunk in response:
            full_reply += chunk.text
            container.markdown(full_reply)

# AI Analysis of Individual Dataset Info

datasets_metadata_options = st.selectbox("Select a Dataset Metadata Info to Analyze: ",
                                datasets_metadata.index,
                                format_func=lambda i : f"ID - {datasets_metadata.loc[i, 'id']} : Dataset Name - {datasets_metadata.loc[i, 'dataset_name']} : Number of Rows - {datasets_metadata.loc[i, 'rows']} : Number of Columns - {datasets_metadata.loc[i, 'columns']}"
                                    )

datasets_metadata_to_analyze = datasets_metadata.loc[datasets_metadata_options]
       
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

        prompt = f"""{datasets_metadata_to_analyze}
        Analyze this Datatset Metadata Info and tell me:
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
                system_instruction="You are a Metadata Info Expert. Analyze information about metadata"),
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


