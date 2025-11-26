# agents/parallel_agent.py

"""
ParallelResourceAgent

Fetches resources from multiple sources "in parallel" using asyncio:
- YouTube
- Google-style curated search (SearchTool)
- Articles / Blogs
- Documentation links
"""

import asyncio
from tools.search_tool import SearchTool


class ParallelResourceAgent:
    def __init__(self):
        self.search_tool = SearchTool()

    async def _youtube_search(self, query: str) -> list:
        # Fake YouTube search URL
        return [
            f"YouTube Search: https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        ]

    async def _google_style_search(self, query: str) -> list:
        # Uses our existing SearchTool
        return self.search_tool.search(query)

    async def _article_search(self, query: str) -> list:
        q = query.replace(" ", "+")
        return [
            f"Medium articles for {query}: https://medium.com/search?q={q}",
            f"Dev.to posts for {query}: https://dev.to/search?q={q}",
        ]

    async def _docs_search(self, query: str) -> list:
        q_dash = query.replace(" ", "-")
        q_plus = query.replace(" ", "+")
        return [
            f"Python Docs search: https://docs.python.org/3/search.html?q={q_plus}",
            f"GFG topic page: https://www.geeksforgeeks.org/{q_dash}/",
        ]

    async def fetch_all(self, query: str) -> dict:
        """
        Run all "searches" in parallel and return a dict grouped by source.
        """
        youtube, google_like, articles, docs = await asyncio.gather(
            self._youtube_search(query),
            self._google_style_search(query),
            self._article_search(query),
            self._docs_search(query),
        )

        return {
            "youtube": youtube,
            "google_curated": google_like,
            "articles": articles,
            "documentation": docs,
        }
