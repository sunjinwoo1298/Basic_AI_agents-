"""Search tool wrapper (placeholder for Tavily/Google integration)."""
import os
from typing import List, Dict


class SearchTool:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("TAVILY_API_KEY")

    def search(self, query: str) -> List[Dict]:
        # Replace with real API calls
        return [{"title": "Example", "url": "https://example.com", "snippet": "..."}]
