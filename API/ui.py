from fastapi import FastAPI
import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

llm = ChatOllama(model='llama3.2:1b')

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant who answer precise and small."),
    MessagesPlaceholder("history"),
    ("human", "{input}")
])

history = InMemoryChatMessageHistory()

chain = prompt | llm

chain_with_history = RunnableWithMessageHistory(
    chain,
    lambda session_id : history,
    input_messages_key= 'input',
    history_messages_key= 'history'
)

