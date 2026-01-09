import streamlit as st

with st.form('Login_form'):
    username = st.text_input('username')
    email = st.text_input('email')
    sub = st.form_submit_button('Login')
    if sub:
        st.success(username)