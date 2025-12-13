import streamlit as st
import time

from app.data.users import get_user_by_username, insert_user
from app.services.user_service import login_user, register_user
from auth import validate_password


st.title(":rainbow[Home]")

# Initialize login status
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Initialize username
if "username" not in st.session_state:
    st.session_state.username = ""


if st.session_state.logged_in == False:
    tab_login, tab_register = st.tabs(["Login", "Register"])

    with tab_login:
        st.subheader("🔐 Login")

        username = st.text_input("Username: ", key = "username")

        password = st.text_input("Password: ", type = "password", key = "password")

        if st.button("Log in", type = "primary"):
            
            if username and password:

                login_successful, login_message = login_user(username, password)
                
                if login_successful:
                    st.success(login_message)
                    st.session_state.logged_in = True
                    st.session_state.username_verified = username
                    st.balloons()
                    time.sleep(2)
                    st.rerun()

                else:
                    st.warning(login_message)

            else:
                if not username:          
                    st.warning("Please enter a username!")

                if not password:
                    st.warning("Please enter a Password!")

    with tab_register:
        st.subheader("Register")

        # Input widgets
        username = st.text_input("Enter a username", key="register_username")
        password = st.text_input("Enter a password", type="password", key="register_password")
        confirm_password = st.text_input("Confirm password", type="password", key="register_confirm")

        # Validation and registration
        if st.button("Create account", type = "primary"):
            
            if username and password and confirm_password:

                if password == confirm_password:
                    password_valid, description = validate_password(password)
                    
                    if password_valid:
                        register_successful, register_message = register_user(username, password, role = "User")

                        if register_successful:
                            st.success(register_message)
                            st.balloons()
                            time.sleep(4)
                            st.rerun()

                        if not register_successful:
                            st.error(register_message)

                    else:
                        st.warning(description)

                else:
                    st.warning("The passwords you entered do not match!")

            else:
                if not username:
                    st.warning("Please enter a Username!")

                if not password:
                    st.warning("Please enter a Password!")

                if not confirm_password:
                    st.warning("Please confirm your password you entered!")               

if st.session_state.logged_in == True:
    username = st.session_state.username
    st.write(f"Hello, {username}! It's great to see you again!")

    if st.button("Go to Cyber Dashboard"):
        st.switch_page("pages/1_Cyber Dashboard.py")

    if st.button("Go to Datasets Metadata Dashboard"):
        st.switch_page("pages/3_Datasets Metadata Dashboard.py")

    if st.button("Go to IT Tickets Dashboard"):
        st.switch_page("pages/5_IT Tickets Dashboard.py")
    
    if st.button("Logout", type = "primary"):
        st.session_state.logged_in = False
        st.rerun()

            


