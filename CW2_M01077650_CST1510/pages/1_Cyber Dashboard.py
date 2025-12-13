import streamlit as st
import time

from app.data.incidents import (get_all_incidents, insert_incident, update_incident_status, delete_incident)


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


st.title(":rainbow[Cyber Incidents Dashboard]")

# Displaying Cyber Incidents
incidents = get_all_incidents()

st.divider()

st.dataframe(incidents, width = "stretch", hide_index = True)

# Adding a New Incident with a Form
st.header("Add a New Incident")
with st.form("Add a New Incident"):
    date = st.date_input("Date: ")
    incident_type = st.selectbox("Incident Type: ", ["Phishing", "Malware", "Ransomware", "Misconfiguration", "DDos", "Unauthorized Access"])
    severity = st.selectbox("Severity: ", ["Low", "Medium", "High"])
    status = st.selectbox("Status: ", ["Open", "In Progress", "Resolved", "Closed"])
    description = st.text_input("Enter a Description: ")

    submitted_new_incident = st.form_submit_button("Add Incident")

    if submitted_new_incident:
        if date and incident_type and severity and status and description:
            insert_incident(date, incident_type, severity, status, description, st.session_state.username_verified)
            st.balloons()
            st.success("Incident has been added!")
            time.sleep(1)
            st.rerun()

        else:
            st.error("Please fill in all the Fields")
    
if not incidents.empty:
    incidents_options = [f"{row['id']} : {row['date']} : {row['incident_type']} : {row['severity']} : {row['status']} : {row['description']}" for _, row in incidents.iterrows()]
    
with st.form("Update Incident Status"):
    
    st.header("Update Incident Status")

    incident_to_edit = st.selectbox("Select an Incident to Update: ",
                                    incidents["id"].tolist(),
                                    format_func=lambda id: incidents_options[incidents["id"].tolist().index(id)]
                                    )
    new_status = st.selectbox("Select a New Status for the Chosen Incident: ", ["New", "In Progress", "Resolved", "Closed"])
    submit_status_update = st.form_submit_button("Update Status")

    if submit_status_update:
        records_changed = update_incident_status(incident_to_edit, new_status)
        st.balloons()
        st.success(f"{records_changed} row(s) have been updated successfully!")
        time.sleep(1)
        st.rerun()

with st.form("Delete an Incident"):

    st.header("Delete an Incident: ")

    incident_to_delete = st.selectbox("Select an Incident to Delete: ",
                                      incidents["id"].tolist(),
                                      format_func=lambda id: incidents_options[incidents["id"].tolist().index(id)]
                                      )
    agree_to_delete = st.checkbox("By ticking this, I agree that this action is permanent and can not be undone")
    submit_delete = st.form_submit_button("Delete Incident")

    if agree_to_delete and submit_delete:
        delete_incident(incident_to_delete)
        st.balloons()
        st.success("Incident has been deleted successfully!")
        time.sleep(1)
        st.rerun()

    if not agree_to_delete and submit_delete:
        st.warning("Please tick the checkbox to proceed!")

        


        

