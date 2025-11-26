from tools.search_tool import SearchTool 


class ResourceAgent:
    """
    Uses SearchTool to fetch study resources.
    """

    def __init__(self):
        self.search_tool = SearchTool()

    def fetch_resources(self, query: str) -> list:
        return self.search_tool.search(query)
