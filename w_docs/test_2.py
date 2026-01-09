# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.messages import HumanMessage, AIMessage
# from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough
# from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import FAISS
# from langchain_core.vectorstores import InMemoryVectorStore
# from langchain_core.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama, OllamaEmbeddings
# from langchain_community.document_loaders import CSVLoader
# from langchain_experimental.agents.agent_toolkits import create_csv_agent
from langchain_experimental.agents import create_pandas_dataframe_agent

# import streamlit as st
import pandas as pd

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
print('agent created successfully')
response = agent.invoke('what are the top 2 articles related to password reset issue? keep the answer small.')
print(response)

# st.title(" LangChain AI-Powered Smart Support Assistant")
# st.markdown("This app recommends relevant articles using LangChain and OpenAI GPT.")

# st.sidebar.header("Knowledge Base Upload")
# uploaded_file = st.sidebar.file_uploader("Upload knowledge base CSV", type=["csv"])
# if uploaded_file:
#     kb = pd.read_csv(uploaded_file)
# else:
#     st.sidebar.info("No file uploaded. Using default sample knowledge base.")
#     kb = pd.read_csv("knowledge_base_sample.csv")

# loader = CSVLoader(file_path="knowledge_base_sample.csv")
# documents = loader.load()
# db = FAISS.from_documents(documents,embedding=llm)
# retriever = db.as_retriever()

# agent = create_csv_agent(llm, 'knowledge_base_sample.csv', verbose = True)

# system_template = """
#         You are an AI support assistant that analyzes customer support tickets and recommends the most relevant help articles.
#         You must only respond with the top 3 most relevant articles in the following format in a chronological order of matching:

#         1. <Article Title> - short reason or summary
#         2. <Article Title> - short reason or summary
#         3. <Article Title> - short reason or summary
# """

# human_template = """
#         Ticket:
#         {ticket}

#         Knowledge Base Articles:
#         {knowledge_base}

#         Return only the top 3 articles as instructed.
# """
# system_prompt = SystemMessagePromptTemplate.from_template(system_template)
# human_prompt = HumanMessagePromptTemplate.from_template(human_template)
# rag_prompt_with_history = ChatPromptTemplate.from_messages([
#     system_prompt,
#     human_prompt
# ])



# st.write('------------')
# ticket_text = st.text_area('')

# if st.button('Find Relevent Articles'):
#     if not ticket_text.strip() :
#         st.warning("Please enter a support ticket.")
#     else:
#         with st.spinner("Analyzing ticket with LangChain.."):
#             articles_text = "\n\n".join(
#                 [f"Title: (row.title) \nContent: {row.content}" for _, row in kb.iterrows ()]
#                 )
            
#         # Run the LangChain prompt
#         response = agent.invoke(ticket_text)

#         st.success("Recommended Articles:")
#         st.markdown(response)