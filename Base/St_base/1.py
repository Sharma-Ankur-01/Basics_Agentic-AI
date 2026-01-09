from langchain_ollama import ChatOllama 
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."), 
    ("human", "{input}"),
])

llm = ChatOllama(model="llama3.2:1b")
chain = prompt | llm

# res = chain.invoke({"input": "Hello, how are you?"})
# if res:
#     st.write(res.content)

chat = st.chat_input("Say something")
if chat:
    st.write(f"User has sent the following prompt: {chat}")
res_2 = chain.invoke({"input": chat})
if res_2.content:
    st.write(res_2.content)