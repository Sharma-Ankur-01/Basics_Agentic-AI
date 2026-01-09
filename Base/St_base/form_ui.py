import streamlit as st

######################################################################

# st.title('Simple form')

# with st.form('My form'):
#     name = st.text_input('Name')
#     email = st.text_input('Email', autocomplete='@test.com')
#     dob = st.date_input('Date of Birth', format='DD/MM/YYYY')

#     submitted = st.form_submit_button('Submit')

# if submitted:
#     st.write('Email address: ', email)

######################################################################

# with st.form('Login_form'):
#     username = st.text_input('username')
#     st.session_state[username] = st.text_input('password', type='password')
#     sub = st.form_submit_button('Login')

# if sub:
#     if username == '' or st.session_state.username == '':
#         st.warning('All fields are required')
#     elif username == 'Admin' and st.session_state.username == '12345':
#         st.success("Login successful")
#     else:
#         st.error("Invalid credentials")

######################################################################

st.title('Form example')
with st.form('Login_form'):
    username = st.text_input('username')
    password = st.text_input('password', type='password')
    sub = st.form_submit_button('Login')

if username not in st.session_state and username != '' and password != '':
    st.session_state[username] = password
    st.warning('New user added!!')
if sub:
    if username == '' or password == '':
        st.warning('All fields are required')
    elif (username in st.session_state) and password == st.session_state[username]:
        st.success("Login successful")
    else:
        st.error("Invalid credentials")
