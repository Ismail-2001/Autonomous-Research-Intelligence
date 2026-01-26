from langchain.tools import tool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from research_agent.utils.web_scraper import scrape_url
from duckduckgo_search import DDGS

# Initialize wrappers
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())

@tool
def search_web(query: str) -> str:
    """
    Search the web for information about a topic.
    Use this when you need current information, facts, or news about any topic.
    Input should be a search query string.
    """
    try:
        results = DDGS().text(query, max_results=5)
        if not results:
            return "No results found."
        
        # Format results
        formatted = []
        for r in results:
            formatted.append(f"Title: {r['title']}\nLink: {r['href']}\nSnippet: {r['body']}")
            
        return "\n\n".join(formatted)
    except Exception as e:
        return f"Search failed: {str(e)}"

@tool
def check_wikipedia(query: str) -> str:
    """
    Search Wikipedia for detailed background information.
    Use this for definitions, historical context, or general knowledge.
    Input should be a simple topic name.
    """
    return wikipedia.run(query)

@tool
def fetch_page(url: str) -> str:
    """
    Fetch and read the full content of a specific webpage URL.
    Use this after finding promising URLs from search results to get the detailed content.
    Input must be a valid http/https URL.
    """
    return scrape_url(url)

@tool
def create_report(content: str) -> str:
    """
    Generate a final report file from the synthesized findings.
    Input should be the full markdown content of the report.
    Returns the file path of the saved report.
    """
    # This is a placeholder for the actual file writing logic
    # In a real agent, this might save to the outputs folder
    import os
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"research_report_{timestamp}.md"
    
    # Assuming standard path relative to this file or configured
    # For now, just basic save
    output_dir = os.path.join("outputs", "reports")
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, "w", encoding='utf-8') as f:
        f.write(content)
        
    return f"Report saved to {filepath}"
