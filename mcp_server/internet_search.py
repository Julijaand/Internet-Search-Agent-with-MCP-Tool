import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

# Load environment variables
load_dotenv()

# Initialize the MCP server
mcp = FastMCP()


@mcp.tool()
def internet_search(query: str) -> str:
    """
    Search the internet using DuckDuckGo and return top results.
    
    Args:
        query: The search query string
        
    Returns:
        A formatted string with search results including titles and snippets
    """
    try:
        # DuckDuckGo HTML search (no API key needed)
        url = "https://html.duckduckgo.com/html/"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        data = {"q": query}
        
        response = requests.post(url, data=data, headers=headers, timeout=10)
        
        if response.status_code != 200:
            return f"Search failed with status code: {response.status_code}"
        
        # Parse HTML results
        soup = BeautifulSoup(response.text, "html.parser")
        results = []
        
        # Find result containers
        result_divs = soup.find_all("div", class_="result__body")[:5]  # Top 5 results
        
        if not result_divs:
            return f"No results found for query: '{query}'"
        
        for idx, div in enumerate(result_divs, 1):
            title_tag = div.find("a", class_="result__a")
            snippet_tag = div.find("a", class_="result__snippet")
            
            title = title_tag.get_text(strip=True) if title_tag else "No title"
            snippet = snippet_tag.get_text(strip=True) if snippet_tag else "No description"
            link = title_tag.get("href", "") if title_tag else ""
            
            results.append(f"{idx}. {title}\n   {snippet}\n   URL: {link}\n")
        
        return f"Search results for '{query}':\n\n" + "\n".join(results)
    
    except requests.exceptions.Timeout:
        return "Error: Search request timed out. Please try again."
    except requests.exceptions.RequestException as e:
        return f"Error performing search: {str(e)}"
    except Exception as e:
        return f"Unexpected error: {str(e)}"


if __name__ == "__main__":
    # Initialize and run the MCP server
    mcp.run(transport='stdio')
