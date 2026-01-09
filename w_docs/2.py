import pandas as pd
from langchain_experimental.agents.agent_toolkits import create_csv_agent
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_ollama import ChatOllama

df = pd.read_csv('knowledge_base_sample.csv')

llm = ChatOllama(model='llama3.2:1b', temperature=0.0)

agent = create_pandas_dataframe_agent(
    llm 
    ,df
    ,verbose = True 
    ,agent_executor_kwargs={"handle_parsing_errors": True}
    ,allow_dangerous_code=True
)
# agent = create_csv_agent(llm, 'knowledge_base_sample.csv', verbose = True, handle_parsing_errors=True, allow_dangerous_code=True)

response = agent.invoke('find the top 3 articles related to password reset issue. And, share with me.')
print(response)