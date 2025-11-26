"""
Search Tool

For now, this is a simple simulated search tool.
Later, you can plug in real web search / Google APIs.

Used by: ResourceAgent
"""


class SearchTool:
    def __init__(self):
        # Simple in-memory "search index"
        self.index = {
            "dsa basics": [
                "GeeksforGeeks - DSA Basics",
                "FreeCodeCamp - Data Structures Playlist",
                "Striver’s SDE Sheet"
            ],
            "python basics": [
                "W3Schools - Python Tutorial",
                "Python Docs - Official Tutorial",
                "Corey Schafer - Python YouTube Playlist"
            ],
            "operating systems": [
                "Neso Academy - OS Playlist",
                "GFG - Operating Systems Notes"
            ]
        }

    def search(self, query: str) -> list:
        """Return a list of resources for the given query."""

        query_lower = query.lower()

        # Exact match
        if query_lower in self.index:
            return self.index[query_lower]

        # Fallback: simple contains search
        results = []
        for key, links in self.index.items():
            if query_lower in key:
                results.extend(links)

        if not results:
            return ["No curated resources found for this query."]

        return results
