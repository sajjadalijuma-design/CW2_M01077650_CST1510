import streamlit as st
import time

from app.data.datasets import (get_all_datasets_metadata, insert_datasets_metadata, update_datasets_metadata_status, delete_datasets_metadata)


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

st.title(":rainbow[Datasets Metadata Dashboard]")

# Displaying Datasets Metadata
datasets_metadata = get_all_datasets_metadata()

st.divider()

st.dataframe(datasets_metadata, width = "stretch", hide_index = True)

# Adding a New Incident with a Form
st.header("Add a New Dataset Metadata")
with st.form("Add a New Dataset Metadata"):
    dataset_name = st.text_input("Enter the Dataset Name: ")
    source = st.selectbox("Source of Data: ", ["OpenData", "Data Hub", "Dark Web"])
    last_updated = st.date_input("When was this last updated? ")
    record_count = st.number_input("How many records are there? ")
    file_size_mb = st.number_input("What is the size of this file in mb? ")

    submitted_new_incident = st.form_submit_button("Add Dataset Metadata")

    if submitted_new_incident:
        if dataset_name and source and last_updated and record_count and file_size_mb:
            insert_datasets_metadata(dataset_name, source, last_updated, record_count, file_size_mb, st.session_state.username_verified)
            st.balloons()
            st.success("Dataset Metadata Info has been added!")
            time.sleep(1)
            st.rerun()

        else:
            st.error("Please fill in all the Fields")
    
if not datasets_metadata.empty:
    datasets_metadata_options = [f"{row['id']} : {row['dataset_name']} : {row['category']} : {row['source']} : {row['record_count']} : {row['file_size_mb']}" for _, row in datasets_metadata.iterrows()]
    

with st.form("Update Dataset Metadata Info"):
    
    st.header("Update Dataset Metadata Info")

    incident_to_edit = st.selectbox("Select an Dataset Metadata to Update: ",
                                    datasets_metadata["id"].tolist(),
                                    format_func=lambda id: datasets_metadata_options[datasets_metadata["id"].tolist().index(id)]
                                    )
    new_record_count = st.number_input("Enter the new number of Record Counts: ")
    submit_status_update = st.form_submit_button("Update Dataset Metadata Info")

    if submit_status_update:
        records_changed = update_datasets_metadata_status(incident_to_edit, new_record_count)
        st.balloons()
        st.success(f"{records_changed} row(s) have been updated successfully!")
        time.sleep(1)
        st.rerun()

with st.form("Delete a Dataset Metadata Info"):

    st.header("Delete a Dataset Metadata Info")

    incident_to_delete = st.selectbox("Select a Dataset Metadata Info to Delete: ",
                                      datasets_metadata["id"].tolist(),
                                      format_func=lambda id: datasets_metadata_options[datasets_metadata["id"].tolist().index(id)]
                                      )
    agree_to_delete = st.checkbox("By ticking this, I agree that this action is permanent and can not be undone")
    submit_delete = st.form_submit_button("Delete Dataset Metadata Info")

    if agree_to_delete and submit_delete:
        delete_datasets_metadata(incident_to_delete)
        st.balloons()
        st.success("Dataset Metadata Info has been deleted successfully!")
        time.sleep(1)
        st.rerun()

    if not agree_to_delete and submit_delete:
        st.warning("Please tick the checkbox to proceed!")

        


        

