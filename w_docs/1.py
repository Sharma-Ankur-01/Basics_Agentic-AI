import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate, ChatPromptTemplate

st.set_page_config(page_title="LangChain Smart Support", layout="wide")

st.title(" LangChain AI-Powered Smart Support Assistant")
st.markdown("This app recommends relevant articles using LangChain and OpenAI GPT.")

st.sidebar.header("Knowledge Base Upload")
uploaded_file = st.sidebar.file_uploader("Upload knowledge base CSV", type=["csv"])
if uploaded_file:
    kb = pd. read_csv (uploaded_file)
else:
    st.sidebar.info("No file uploaded. Using default sample knowledge base.")
    kb = pd.read_csv("knowledge_base_sample.csv")

st.write("### Knowledge Base Preview")
st.dataframe(kb.head())

llm = ChatOllama(model="llama3.2:1b", temperature=0.4)

system_template = """
        You are an AI support assistant that analyzes customer support tickets and recommends the most relevant help articles.
        You must only respond with the top 3 most relevant articles in the following format:

        1. <Article Title> - short reason or summary
        2. <Article Title> - short reason or summary
        3. <Article Title> - short reason or summary
"""

human_template = """
        Ticket:
        {ticket}

        Knowledge Base Articles:
        {knowledge_base}

        Return only the top 3 articles as instructed.
"""

system_prompt = SystemMessagePromptTemplate.from_template(system_template)
human_prompt = HumanMessagePromptTemplate.from_template(human_template)
chat_prompt = ChatPromptTemplate.from_messages([system_prompt, human_prompt])

chain = chat_prompt | llm

st.write('------------')
ticket_text = st.text_area('')

if st.button('Find Relevent Articles'):
    if not ticket_text.strip() :
        st. warning("Please enter a support ticket.")
    else:
        with st. spinner("Analyzing ticket with LangChain.."):
            articles_text = "\n\n".join(
                [f"Title: (row.title) \nContent: {row.content}" for _, row in kb. iterrows ()]
                )
            
        # Run the LangChain prompt
        response = chain.invoke({'ticket':ticket_text, 'knowledge_base': articles_text})

        st. success("Recommended Articles:")
        st. markdown(response)

        # Log results
        # log_entry = pd.DataFrame([{ "ticket": ticket_text, "recommendations": response}])

        # if os.path.exists("usage_log.csv") :
        #     log_entry.to_csv("usage_log. csv", mode="a",
        #     header=False, index=False)
        # else:
        #     log_entry.to_csv("usage_log.csv", index=False)