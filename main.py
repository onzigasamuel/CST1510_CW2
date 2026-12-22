import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user
from app_model.session import init_session, log_in, log_out

init_session()
# Page configuration
st.set_page_config(
    page_title="COVID-19 Data Analysis",
    page_icon="🦠",
    layout="wide"
)

# Database connection
conn = connect_database()
create_user_table(conn)

# Initialise session
init_session()

st.title("COVID-19 Data Analysis")
st.write("Welcome to the COVID-19 Data Analysis Application")


if not st.session_state.logged_in:

    option = st.radio("Choose an option", ["Login", "Register"])

    if option == "Register":
        st.subheader("Create an account")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            if username and password:
                success = register_user(conn, username, password)

                if success:
                    st.success("Account created successfully!")
                else:
                    st.error("Username already exists.")
            else:
                st.warning("Please complete all fields.")

    else:
        st.subheader("Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user = login_user(conn, username, password)

            if user:
                log_in(user[1])
                st.rerun()
            else:
                st.error("Incorrect username or password.")

else:
    st.sidebar.title("Navigation")
    st.sidebar.write(f"Logged in as: {st.session_state.username}")

    if st.sidebar.button("Logout"):
        log_out()
        st.rerun()

    st.success(f"Welcome, {st.session_state.username}!")

conn.close()