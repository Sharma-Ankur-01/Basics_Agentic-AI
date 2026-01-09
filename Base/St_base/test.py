import streamlit as st

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

st.set_page_config(page_title="Stable LangChain Chatbot")
st.title("Session-Stable Chatbot")

# --------------------------------------------------
# Initialize persistent session state
# --------------------------------------------------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(id(st.session_state))

if "store" not in st.session_state:
    st.session_state.store = {}

session_id = st.session_state.session_id
store = st.session_state.store

# --------------------------------------------------
# Message history handler (your logic, corrected)
# --------------------------------------------------
def get_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# --------------------------------------------------
# Initialize LLM + Chain ONCE
# --------------------------------------------------
if "conversation" not in st.session_state:
    llm = ChatOllama(model= "llama3.2:1b")

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    chain = prompt | llm

    st.session_state.conversation = RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="input",
        history_messages_key="history",
    )

conversation = st.session_state.conversation

# --------------------------------------------------
# User Input
# --------------------------------------------------
user_input = st.text_input("Ask me anything")

if user_input:
    response = conversation.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": session_id}}
    )

    st.markdown(f"**Assistant:** {response.content}")

# --------------------------------------------------
# Render chat history
# --------------------------------------------------
st.subheader("Conversation History")

for msg in get_history(session_id).messages:
    role = "You" if msg.type == "human" else "Assistant"
    st.markdown(f"**{role}:** {msg.content}")
