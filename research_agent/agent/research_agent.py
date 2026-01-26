from typing import TypedDict, List, Annotated
import operator
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from .tools import search_web, check_wikipedia, fetch_page, create_report
from .prompts import PLANNER_PROMPT, ANALYZER_PROMPT, WRITER_PROMPT
import os

# Define Agent State
class ResearchState(TypedDict):
    query: str
    plan: str
    search_results: List[str]
    scraped_content: List[dict] # Formatted as {"url": url, "content": text}
    findings: str
    report: str
    iteration: int
    messages: Annotated[List[BaseMessage], operator.add]

from dotenv import load_dotenv

load_dotenv()

# Initialize LLM
# Priority: DeepSeek -> Anthropic -> OpenAI
# We defer initialization or use a placeholder if no key is found to avoid import-time crashes.

# Initialize LLM dynamically
def get_llm():
    if os.getenv("DEEPSEEK_API_KEY"):
        return ChatOpenAI(
            model="deepseek-chat", 
            api_key=os.getenv("DEEPSEEK_API_KEY"), 
            base_url="https://api.deepseek.com"
        )
    elif os.getenv("ANTHROPIC_API_KEY"):
        return ChatAnthropic(model="claude-3-sonnet-20240229")
    elif os.getenv("OPENAI_API_KEY"):
        return ChatOpenAI(model="gpt-4o")
    else:
        return None

# Nodes
def plan_node(state: ResearchState):
    llm = get_llm()
    if not llm:
        return {"messages": [SystemMessage(content="Error: No API Key configured. Please enter your DeepSeek API Key in the sidebar.")]}
        
    messages = [
        SystemMessage(content=PLANNER_PROMPT.format(query=state['query'])),
        HumanMessage(content="Create the plan.")
    ]
    response = llm.invoke(messages)
    return {"plan": response.content, "messages": [response]}

def search_node(state: ResearchState):
    # Perform searches based on query
    results = search_web.invoke(state['query'])
    return {"search_results": [results]}

def scrape_node(state: ResearchState):
    """Deep Research: Visit URLs found in search and extract detail"""
    import re
    search_text = "\n".join(state['search_results'])
    # Extract URLs from search snippets using regex
    urls = list(set(re.findall(r'(https?://[^\s\)\n]+)', search_text)))[:3] # Top 3 URLs
    
    scraped = []
    for url in urls:
        if any(x in url.lower() for x in ["google", "duckduckgo", "bing"]): continue
        content = fetch_page.invoke(url)
        scraped.append({"url": url, "content": content[:4000]}) # Get more depth
        
    return {"scraped_content": scraped}

def analyze_node(state: ResearchState):
    llm = get_llm()
    # Use the rich scraped content instead of snippets
    context = "\n\n".join([f"Source: {s['url']}\nContent: {s['content']}" for s in state['scraped_content']])
    if not context:
        context = "\n".join(state['search_results'])
        
    messages = [
        SystemMessage(content=ANALYZER_PROMPT.format(query=state['query'], search_results=context)),
        HumanMessage(content="Synthesize the deep research findings.")
    ]
    response = llm.invoke(messages)
    return {"findings": response.content}

def report_node(state: ResearchState):
    llm = get_llm()
    # Track sources for the writer to include in references
    sources = "\n".join([f"- {s['url']}" for s in state['scraped_content']])
    findings_with_sources = f"{state['findings']}\n\nSOURCES ACCESSED:\n{sources}"
    
    messages = [
        SystemMessage(content=WRITER_PROMPT.format(query=state['query'], findings=findings_with_sources)),
        HumanMessage(content="Write the final report with citations.")
    ]
    response = llm.invoke(messages)
    # Save the report
    try:
        create_report.invoke(response.content)
    except:
        pass # Handle if file writing fails
    return {"report": response.content}

# Build Graph
builder = StateGraph(ResearchState)

builder.add_node("planner", plan_node)
builder.add_node("searcher", search_node)
builder.add_node("scraper", scrape_node) # NEW NODE
builder.add_node("analyst", analyze_node)
builder.add_node("writer", report_node)

builder.set_entry_point("planner")

builder.add_edge("planner", "searcher")
builder.add_edge("searcher", "scraper") # Link searcher to scraper
builder.add_edge("scraper", "analyst")  # Link scraper to analyst
builder.add_edge("analyst", "writer")
builder.add_edge("writer", END)

research_graph = builder.compile()

def run_research_agent(query: str):
    """Entry point to run the agent"""
    initial_state = {
        "query": query, 
        "messages": [], 
        "search_results": [], 
        "scraped_content": [], 
        "findings": "", 
        "report": "", 
        "iteration": 0
    }
    result = research_graph.invoke(initial_state)
    return result
