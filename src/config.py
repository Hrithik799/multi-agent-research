import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

MAX_REVISIONS = 2


def get_llm():
    return ChatGoogleGenerativeAI(model=os.getenv("LLM_MODEL", "gemini-2.5-flash"))


def text_of(msg) -> str:
    """Gemini returns content as a list of blocks; flatten to plain text."""
    c = msg.content
    if isinstance(c, str):
        return c
    return "".join(p.get("text", "") for p in c if isinstance(p, dict) and p.get("type") == "text")