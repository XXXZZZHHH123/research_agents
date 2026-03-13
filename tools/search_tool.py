import os
from tavily import TavilyClient


def search_web(query: str) -> str:
    """
    Search the web using Tavily and return a concise text summary
    of the top search results.
    """

    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY is not set in environment variables.")

    client = TavilyClient(api_key=api_key)

    response = client.search(
        query=query,
        max_results=5
    )

    results = response.get("results", [])
    if not results:
        return "No search results found."

    formatted_results = []
    for i, item in enumerate(results, start=1):
        title = item.get("title", "")
        content = item.get("content", "")
        url = item.get("url", "")
        formatted_results.append(
            f"{i}. {title}\n{content}\nSource: {url}"
        )

    return "\n\n".join(formatted_results)