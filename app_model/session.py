import streamlit as st


def init_session():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if "username" not in st.session_state:
        st.session_state.username = ""


def log_in(username):
    st.session_state.logged_in = True
    st.session_state.username = username


def log_out():
    st.session_state.logged_in = False
    st.session_state.username = ""


def require_login():
    init_session()

    if not st.session_state.logged_in:
        st.warning("Please log in to access this page.")
        st.stop()