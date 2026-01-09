import streamlit as st

###################################################################

# st.write('Hello, how are you?')

# message = st.chat_message("assistant")
# message.write("Hello human")

# count = 0
# increment = st.button('Increment')
# if increment:
#     count += 1
# st.write('Count = ', count)

# prompt = st.chat_input("Say something")
# if prompt:
#     st.write(f"User has sent the following prompt: {prompt}")

###################################################################

# st.session_state['key1'] = 'value1'
# st.session_state['a'] = 10

# st.write(st.session_state)

# st.session_state['key1'] = 'value2'

# st.write(st.session_state.key1)

###################################################################

# st.title('Counter example')
# if 'count' not in st.session_state:
#     st.session_state.count = 0

# increment = st.button('Increment')
# if increment:
#     st.session_state.count += 1

# st.write('Count= ', st.session_state.count)

###################################################################

text = st.text_input('Enter new text')
if st.button('Show text'):
    st.write('You entered: ', text)