import streamlit as st
import bcrypt
import time

from app.services.user_service import (login_user, delete_user, change_password)
from auth import validate_password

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

st.title(":rainbow[Settings]")

tab_change_password, tab_delete_account = st.tabs(["Change Password", "Delete Account"])

with tab_change_password:
    username = st.session_state.username_verified

    password = st.text_input("Enter your Current Password: ", type = "password", key = "password_for_cp")

    new_password = st.text_input("Enter a New Password: ", type = "password", key = "new_password")

    if st.button("Change Password", type = "primary"):
            
        if password and new_password:

            login_successful, login_message = login_user(username, password)
                
            if login_successful:
                
                password_valid, description = validate_password(new_password)

                if password_valid:
                    st.success("Your password will now be updated. You will be required to login again...")
                    password_hash = bcrypt.hashpw(new_password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')
                    change_password(username, password_hash)
                    st.balloons()
                    time.sleep(2)
                    st.session_state.logged_in = False
                    st.switch_page("Home.py")

                else:
                    st.warning(description)

            else:
                st.warning(login_message)

        else:

            if not password:
                st.warning("Please enter a Password!")

            if not new_password:
                st.warning("Please enter a new Password!")

with tab_delete_account:
    username = st.session_state.username_verified

    password = st.text_input("Enter your Password: ", type = "password", key = "password_for_deletion")

    agree_to_delete = st.checkbox("By ticking, I acknowledge that this is a permanent action and cannot be undone")

    if st.button("Delete Account", type = "primary"):
            
        if password and agree_to_delete:

            login_successful, login_message = login_user(username, password)
                
            if login_successful:
                st.success("Your account will now be deleted...")
                delete_user(username)
                st.balloons()
                time.sleep(2)
                st.session_state.logged_in = False
                st.switch_page("Home.py")

            else:
                st.warning(login_message)

        else:
            if not agree_to_delete:          
                st.warning("Please agree to the condition!")

            if not password:
                    st.warning("Please enter a Password!")