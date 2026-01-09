from langchain_ollama import ChatOllama 
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder 
from langchain_community.chat_message_histories.in_memory import ChatMessageHistory 
from langchain_core.runnables import RunnableWithMessageHistory 
from langchain_core.runnables import RunnableLambda

llm = ChatOllama(model="llama3.2:1b")

#history = ChatMessageHistory()
#history.add_user_message ("Hi I am a user.")
#history.add_ai_message("Hello! How can I assist you today?")
#print(history)

prompt = ChatPromptTemplate.from_messages([
    ('system','You are an AI assistant.'),
    MessagesPlaceholder(variable_name='history'),
    ('human','{input}')
])
chain = prompt | llm
#chain = RunnableLambda(lambda x: x["input"].upper())

chain_with_memory = RunnableWithMessageHistory(
    chain, 
    lambda _: ChatMessageHistory(),
    input_messages_key="input",
    history_messages_key="history"
)

app = chain_with_memory.invoke(
    {"input": "where is germany!"},
    config={"configurable": {"session_id": "user1"}}
)

print(app)
