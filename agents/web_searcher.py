from crewai import Agent
from tavily import TavilyClient
from langchain_community.tools.tavily_search.tool import TavilySearchResults

def make_search_agent() -> Agent:
    tavily_tool = TavilySearchResults(k=5)
    return Agent(
        name="WebSearcher",
        role="Finds recent, reputable sources for the query",
        tools=[tavily_tool],
        memory=True,
        max_tokens=2048,
    )
