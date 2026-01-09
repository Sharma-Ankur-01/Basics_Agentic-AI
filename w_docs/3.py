from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_experimental.agents import create_pandas_dataframe_agent

import streamlit as st
import pandas as pd

st.title(" LangChain AI-Powered Smart Support Assistant")
st.markdown("This app recommends relevant articles using LangChain and OpenAI GPT.")

filePath = 'knowledge_base_sample.csv'
df = pd.read_csv(filePath)
    
llm = ChatOllama(model='tinyllama', temperature=0)

agent = create_pandas_dataframe_agent(
    llm, 
    df, 
    verbose = True, 
    agent_executor_kwargs= {'handle_parsing_errors': True}, 
    allow_dangerous_code=True
)

st.write('------------')
ticket_text = st.text_area('')

if st.button('Find Relevent Articles'):
    if not ticket_text.strip() :
        st.warning("Please enter a support ticket.")
    else:
        response = agent.invoke(ticket_text)

        st.success("Recommended Articles:")
        st.markdown(response)
