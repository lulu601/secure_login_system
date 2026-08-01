import streamlit as st
import bcrypt

# User database (demo purpose)
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.title("Secure Login System")

menu = st.sidebar.selectbox("Menu", ["Register", "Login"])

# Registration
if menu == "Register":
    st.subheader("User Registration")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        if username and password:
            hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
            st.session_state.users[username] = hashed
            st.success("Registration Successful!")
        else:
            st.error("Please fill all fields")

# Login
if menu == "Login":
    st.subheader("User Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in st.session_state.users:
            stored_hash = st.session_state.users[username]

            if bcrypt.checkpw(password.encode(), stored_hash):
                st.session_state.logged_in = True
                st.success("Login Successful!")
            else:
                st.error("Wrong Password")
        else:
            st.error("User not found")

# Logged in page
if st.session_state.logged_in:
    st.write("✅ Welcome to Secure Dashboard")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.success("Logged Out Successfully")