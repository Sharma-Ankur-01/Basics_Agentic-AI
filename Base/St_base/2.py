from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories.in_memory import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langgraph.prebuilt import create_react_agent
from langchain.tools import tool
from langchain_core.tools import Tool

import streamlit as st

llm = ChatOllama(model= "llama3.2:1b")

# Create prompt for the REACT agent + memory
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant who answer precise and small."),
    MessagesPlaceholder("history"),
    ("human", "{input}")
])

chain = prompt | llm

store = {}
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

app = RunnableWithMessageHistory(
    runnable= chain, 
    get_session_history= get_session_history, 
    input_messages_key= "input", 
    history_messages_key= "history",
)

st.title('Chat Model')

message = st.chat_message("assistant")

session = "user123"

chat = st.chat_input("Say something")

res1 = app.invoke(
    {"input": chat}, 
    config= {"configurable": {"session_id": session}}
)

if chat:
    st.write(res1.content)
