import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_classic.agents import initialize_agent, AgentType, Tool
from langchain_core.tools import Tool
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough

app = FastAPI()

# 1. Initialize Ollama Llama 3.2
llm = ChatOllama(model="llama3.2:1b")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 2. Setup Vector Store (The "Knowledge Base")
# For production, you'd load actual manuals/PDFs here
docs = [
    "LangChain helps developers build LLM applications.",
    "FAISS is used for vector similarity search.",
    "Chat history must be manually maintained in LangChain 1.1.",
    "Retrievers are used in RAG pipelines.",
    "OpenAI embeddings create vector representations."
]

embeddings = OllamaEmbeddings(model='llama3.2:1b', )

vector_store = FAISS.from_texts(docs, embeddings)
# rag_chain = RetrievalQA.from_chain_type(llm=llm, retriever=vector_store.as_retriever())

retriever = vector_store.as_retriever()
def get_context_from_retriever(question_dict):
    # The input to this function will be a dictionary, e.g., {'question': '...'}
    docs = retriever.invoke(question_dict["question"])
    return "\n".join([d.page_content for d in docs])
runnable = RunnablePassthrough.assign(context=get_context_from_retriever)

rag_chain = (
    runnable | llm
)

# 3. Define Agent Tools
tools = [
    Tool(
        name="KnowledgeBase",
        func=rag_chain.invoke,
        description="Search this for technical documentation."
    )
]

# 4. Initialize Agent
agent = initialize_agent(
    tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, handle_parsing_errors=True, verbose=True
)

class TicketRequest(BaseModel):
    query: str

@app.post("/resolve")
async def resolve_ticket(request: TicketRequest):
    response = agent.invoke(request.query)
    return {"resolution": response[0]}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)