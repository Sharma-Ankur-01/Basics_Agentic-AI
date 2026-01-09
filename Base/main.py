from langchain_ollama import ChatOllama
#from langchain_core.prompts import ChatPromptTemplate, MessagePlaceHolder

#print('running')
llm = ChatOllama(model='llama3.2:1b')

res=llm.invoke('hello, world')
print(res)
'''
prompt = ChatPromtTemplate.from_message([
    ('system', 'You are an AI assistant.'),
    MessagesPlaceholder(variable_name='history'),
    ('human', '{input}')
])

chain = prompt | llm #chain can be used to invoke

store = {}
def get_history(session_id:str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
        return store[session_id]
    
app = RunnableWithMessageHistory(
    runnable = chain,
    get_session_history = get_history
    input_message_key = 'input',
    history_messages_key = 'history'
)

get_history('1')
'''