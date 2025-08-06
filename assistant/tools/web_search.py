import requests

class WebSearchTool:
    """
    Tool for performing web searches using DuckDuckGo or Brave API.
    """
    def __init__(self, api_key=None):
        self.api_key = api_key

    def search(self, query):
        # Example: DuckDuckGo Instant Answer API (no key required)
        url = f"https://api.duckduckgo.com/?q={query}&format=json"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    # TODO: Add Brave API support if api_key is provided