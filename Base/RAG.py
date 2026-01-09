from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama, OllamaEmbeddings

llm = ChatOllama(model='llama3.2:1b')
# texts = "FAISS is used for vector similarity search."
texts = [
    "LangChain helps developers build LLM applications.",
    "FAISS is used for vector similarity search.",
    "Chat history must be manually maintained in LangChain 1.1.",
    "Retrievers are used in RAG pipelines.",
    "OpenAI embeddings create vector representations."
]

embeddings = OllamaEmbeddings(model='llama3.2:1b', )

# vectorstore = InMemoryVectorStore.from_texts(
#     [texts],
#     embedding=embeddings,
# )

db = FAISS.from_texts(texts, embeddings)
retriever = db.as_retriever()
# retriever = vectorstore.as_retriever()

store = {}
def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

rag_prompt_with_history = ChatPromptTemplate.from_messages([
    ("system", "Use the retrieved context to answer the user in one line."),
    MessagesPlaceholder("history"), # This is where the history will be injected
    ("human", "{question}\n\nContext:\n{context}")
])

def get_context_from_retriever(question_dict):
    # The input to this function will be a dictionary, e.g., {'question': '...'}
    docs = retriever.invoke(question_dict["question"])
    return "\n".join([d.page_content for d in docs])

runnable = RunnablePassthrough.assign(context=get_context_from_retriever)

rag_chain_with_context = (
    runnable | rag_prompt_with_history | llm
)

conversational_rag_chain_with_history = RunnableWithMessageHistory(
    rag_chain_with_context,
    get_session_history,
    input_messages_key="question", # Key in the input dict for the user's question
    history_messages_key="history", # Key in the prompt for the chat history
)

def ask_with_managed_history(question: str, session_id: str = "default_session"):
    response = conversational_rag_chain_with_history.invoke(
        {"question": question}, # Input only needs the question now
        config={
            "configurable": {"session_id": session_id}
        }
    )
    return response.content

store.clear

print("User (session1): What is FAISS?")
print("AI (session1):", ask_with_managed_history("What is FAISS?", session_id="session1"))

print("\nUser (session1): What did I ask earlier?")
print("AI (session1):", ask_with_managed_history("What did I ask earlier?", session_id="session1"))

print("\nUser (session2): How does LangChain handle memory?")
print("AI (session2):", ask_with_managed_history("How does LangChain handle memory?", session_id="session2"))

print("\nUser (session1): And what about LangChain's memory?")
print("AI (session1):", ask_with_managed_history("And what about LangChain's memory?", session_id="session1"))

# prompt = ChatPromptTemplate.from_messages([
#     ("system", "Use the retrieved context to answer the user."),
#     ("human", "{question}\n\nContext:\n{context}")
# ])

# chain = prompt | llm
# # chain = prompt | retriever
# history = []   # store HumanMessage + AIMessage objects

# def ask(question):
#     global history

#     # Retrieve context documents
#     docs = retriever.invoke(question)
#     context = "\n".join([d.page_content for d in docs])

#     # Add human message to history
#     history.append(HumanMessage(content=question))

#     # Run the RAG chain
#     response = chain.invoke({
#         "context": context,
#         "messages": history,
#         "question": question
#     })

#     # Add AI reply to history
#     history.append(AIMessage(content=response.content))

#     return response.content

# print("User: What is FAISS?")
# print("AI:", ask("What is FAISS?"))

# print("\nUser: What did I ask earlier?")
# print("AI:", ask("What did I ask earlier?"))

# print("\nUser: How does LangChain handle memory?")
# print("AI:", ask("How does LangChain handle memory?"))