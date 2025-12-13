import streamlit as st
import time

from app.data.tickets import (get_all_it_tickets, insert_it_tickets, update_it_tickets, delete_it_tickets)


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

st.title(":rainbow[IT Tickets Dashboard]")

# Displaying Cyber Incidents
it_tickets = get_all_it_tickets()

st.divider()

st.dataframe(it_tickets, width = "stretch", hide_index = True)

# Adding a New Incident with a Form
st.header("Add a New IT Ticket")
with st.form("Add a New Incident"):
    priority = st.selectbox("Select a Priority:", ["Low", "Medium", "High", "Critical"])
    status = st.selectbox("Select a Status: ", ["Open", "In Progress", "Resolved", "Closed"])
    assigned_to = st.selectbox("Who was this task assigned to? ", ["Matthew", "Michael", "Samuel"])
    description = st.text_input("Description: ")

    submitted_new_it_ticket = st.form_submit_button("Add IT Ticket")

    if submitted_new_it_ticket:
        if priority and status and assigned_to and description:
            insert_it_tickets(priority, status, assigned_to, description)
            st.balloons()
            st.success("IT Ticket has been added!")
            time.sleep(1)
            st.rerun()

        else:
            st.error("Please fill in all the Fields")
    
if not it_tickets.empty:
    it_tickets_options = [f"{row['ticket_id']} : {row['priority']} : {row['status']} : {row['description']} : {row['created_date']} : {row['resolution_time']} : {row['assigned_to']}" for _, row in it_tickets.iterrows()]
    
with st.form("Update IT Ticket Status"):
    
    st.header("Update IT Ticket Status")

    it_tickets_to_edit = st.selectbox("Select an IT Ticket to Update: ",
                                    it_tickets["id"].tolist(),
                                    format_func=lambda id: it_tickets_options[it_tickets["id"].tolist().index(id)]
                                    )
    new_status = st.selectbox("Select a New Status for the Chosen IT Ticket: ", ["Open", "In Progress", "Resolved", "Closed"])
    submit_status_update = st.form_submit_button("Update Status")

    if submit_status_update:
        records_changed = update_it_tickets(it_tickets_to_edit, new_status)
        st.balloons()
        st.success(f"{records_changed} row(s) have been updated successfully!")
        time.sleep(1)
        st.rerun()

with st.form("Delete an IT Ticket"):

    st.header("Delete an IT Ticket: ")

    incident_to_delete = st.selectbox("Select an Incident to Delete: ",
                                      it_tickets["id"].tolist(),
                                      format_func=lambda id: it_tickets_options[it_tickets["id"].tolist().index(id)]
                                      )
    agree_to_delete = st.checkbox("By ticking this, I agree that this action is permanent and can not be undone")
    submit_delete = st.form_submit_button("Delete IT Ticket")

    if agree_to_delete and submit_delete:
        delete_it_tickets(incident_to_delete)
        st.balloons()
        st.success("Incident has been deleted successfully!")
        time.sleep(1)
        st.rerun()

    if not agree_to_delete and submit_delete:
        st.warning("Please tick the checkbox to proceed!")

        


        

