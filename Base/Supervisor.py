from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun, DuckDuckGoSearchResults
from langgraph_supervisor import create_supervisor


# search = DuckDuckGoSearchRun()
# print(search.invoke("what is AI"))

def search_ddgo(query: str):
    """DuckDuckGo search"""
    search = DuckDuckGoSearchRun()
    return search.invoke(query)

# search_ddgo("what are mammals")

llm = ChatOllama(model= "llama3.2:1b")

def add(a: float,b: float):
    """adding"""
    return a + b

def multiply(a: float,b: float):
    """multiplying"""
    return a * b
    
math_agent = create_react_agent(
    model=llm,
    tools=[add, multiply],
    name="math_agent",
    prompt="You are a math agent. Always use one tool at a time"
)

research_agent = create_react_agent(
    model=llm,
    tools=[search_ddgo],
    name="res_agent",
    prompt="You are a world class reasearcher with access to web search. Do not do any math"
)

workflow = create_supervisor(
    [research_agent, math_agent],
    model=llm,
    prompt=(
        "You are a team supervisor managing a research expert and a math expert"
        "For current events, use res_agent"
        "For math agent, use mth_agent"
    )
)

# app = workflow.compile()
# result = app.invoke({
#     "messages": [{"role": "user", "content": "what is quantum computing ?"}]
# })

app = workflow.compile()
result = app.invoke({
    "messages": [{"role": "user", "content": "what is the temperature in Delhi ? Multiply the temperature by 2 and then add 3 to the result"}]
})

# print(result['messages'][-1].content)
for m in result['messages']:
    m.pretty_print()

