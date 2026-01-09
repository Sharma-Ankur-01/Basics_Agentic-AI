from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

import streamlit as st

llm = ChatOllama(model= "llama3.2:1b")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant who answer precise and small."),
    MessagesPlaceholder("history"),
    ("human", "{input}")
])

store = {} # store sessions here
def get_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chain = prompt | llm

chain_with_history = RunnableWithMessageHistory(
    chain,
    get_history,
    input_messages_key= 'input',
    history_messages_key= 'history'
)




# if "session_id" not in st.session_state:
#     st.session_state.session_id = str(id(st.session_state))

# session_id = st.session_state.session_id

# user_input = st.text_input("Ask me anything")

# if user_input:
#     response = chain_with_history.invoke(
#         {"input": user_input},
#         config={"configurable": {"session_id": session_id}}
#     )

#     st.markdown(f"**Assistant:** {response.content}")

# st.subheader("Conversation History")

# for msg in get_history(session_id).messages:
#     role = "You" if msg.type == "human" else "Assistant"
#     st.markdown(f"**{role}:** {msg.content}")

# config = {"configurable": {"session_id": 'user_1'}}

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# user_input = st.text_input("Ask me anything:")

# if user_input:
#     response = chain_with_history.invoke({'input': user_input}, config=config)

#     st.session_state.chat_history.append(("You", user_input))
#     st.session_state.chat_history.append(("Assistant", response))

# for role, message in st.session_state.chat_history:
#     if role == "You":
#         st.markdown(f"**You:** {message}")
#     else:
#         st.markdown(f"**Assistant:** {message}")

# chat = st.chat_input('Write your query')

# while chat:
#     with st.chat_message('user'):
#         st.markdown(chat)
    
#     res = chain_with_history.invoke({'input': chat}, config=config)
#     with st.chat_message("ai"):
#         st.markdown(res.content)


# chat = st.chat_input('Write your query')
# res = chain_with_history.invoke({'input': chat}, config=config)
# if chat:
#     human_msg = st.chat_message('user')
#     ai_msg = st.chat_message('ai')
#     human_msg.write(chat)
#     ai_msg.write(res.content)

# human_msg = st.chat_message('user')
# ai_msg = st.chat_message('ai')
# res = chain_with_history.invoke({'input': 'What is AI'}, config=config)
# human_msg.write("What is AI")
# ai_msg.write(res.content)

# res_2 = chain_with_history.invoke({'input': 'What i asked earlier'}, config=config)
# human_msg.write("What i asked earlier")
# ai_msg.write(res_2.content)