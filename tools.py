from datetime import datetime
from langchain_core.tools import tool
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper

_search = DuckDuckGoSearchRun()
_wiki = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=2000)
)


@tool
def search_tool(query: str) -> str:
    """Search the web for current information."""
    return _search.run(query)


@tool
def wiki_tool(query: str) -> str:
    """Look up a topic on Wikipedia."""
    return _wiki.run(query)


@tool
def save_tool(data: str) -> str:
    """Save research data to a text file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("research_output.txt", "a", encoding="utf-8") as f:
        f.write(f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n")
    return "Data successfully saved to research_output.txt"