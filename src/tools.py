import math
import os

from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()


@tool
def web_search(query: str) -> str:
    """Search the web for current information. Returns titles, URLs and snippets."""
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    res = client.search(query=query, max_results=4)
    return "\n\n".join(
        f"{r['title']} ({r['url']})\n{r['content']}" for r in res["results"]
    )


@tool
def python_calc(expression: str) -> str:
    """Evaluate a math expression, e.g. '(1200*0.18)/12'. Supports math functions."""
    allowed = {k: v for k, v in vars(math).items() if not k.startswith("_")}
    try:
        return str(eval(expression, {"__builtins__": {}}, allowed))
    except Exception as e:
        return f"Error: {e}"


TOOLS = [web_search, python_calc]