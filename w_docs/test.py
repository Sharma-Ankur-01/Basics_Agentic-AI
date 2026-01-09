import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

from langchain_experimental.agents.agent_toolkits import create_csv_agent
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough
from langchain_community.document_loaders import CSVLoader

st.set_page_config(page_title="LangChain Smart Support", layout="wide")

st.title(" LangChain AI-Powered Smart Support Assistant")
st.markdown("This app recommends relevant articles using LangChain and OpenAI GPT.")

st.sidebar.header("Knowledge Base Upload")
uploaded_file = st.sidebar.file_uploader("Upload knowledge base CSV", type=["csv"])
if uploaded_file:
    kb = pd.read_csv(uploaded_file)
else:
    st.sidebar.info("No file uploaded. Using default sample knowledge base.")
    kb = pd.read_csv("knowledge_base_sample.csv")

st.write("### Knowledge Base Preview")
st.dataframe(kb.head())

llm = ChatOllama(model="llama3.2:1b")
loader = CSVLoader(file_path="knowledge_base_sample.csv")
documents = loader.load()
embeddings = OllamaEmbeddings(model='llama3.2:1b')
db = FAISS.from_documents(documents,embedding=embeddings)
retriever = db.as_retriever()

# store = {}
# def get_session_history(session_id: str) -> BaseChatMessageHistory:
#     if session_id not in store:
#         store[session_id] = InMemoryChatMessageHistory()
#     return store[session_id]

system_template = """
        You are an AI support assistant that analyzes customer support tickets and recommends the most relevant help articles.
        You must only respond with the top 3 most relevant articles in the following format in a chronological order of matching:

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
# chat_prompt = ChatPromptTemplate.from_messages([system_prompt, human_prompt])
rag_prompt_with_history = ChatPromptTemplate.from_messages([
    system_prompt,
    # MessagesPlaceholder("history"), # This is where the history will be injected
    human_prompt
])

def get_context_from_retriever(question_dict):
    # The input to this function will be a dictionary, e.g., {'question': '...'}
    docs = retriever.invoke(question_dict["question"])
    return "\n".join([d.page_content for d in docs])

runnable = RunnablePassthrough.assign(context=get_context_from_retriever)

rag_chain_with_context = (
    runnable | rag_prompt_with_history | llm
)

# chain = chat_prompt | llm

# conversational_rag_chain_with_history = RunnableWithMessageHistory(
#     rag_chain_with_context,
#     get_session_history,
#     input_messages_key="question", # Key in the input dict for the user's question
#     history_messages_key="history", # Key in the prompt for the chat history
# )

def ask_with_managed_history(question: str, session_id: str = "default_session"):
    response = rag_chain_with_context.invoke(
        {"question": question, "knowledge_base": get_context_from_retriever, "ticket": kb['title']}, # Input only needs the question now
        config={
            "configurable": {"session_id": session_id}
        }
    )
    return response.content

# store.clear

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
        response = ask_with_managed_history(ticket_text, session_id="session1")

        st.success("Recommended Articles:")
        st.markdown(response)