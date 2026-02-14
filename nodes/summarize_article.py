"""
Node: Summarize Article using LLM
"""

from state import ArticleState
from services.llm_service import LLMService


llm_service = LLMService()


def summarize_article(state: ArticleState) -> ArticleState:
    """
    Generate summary of article.
    """

    prompt = """
    Summarize in:
    - 5 bullet points
    - Maximum 150 words
    - Simple English
    """

    response = llm_service.generate(prompt + "\n\n" + state["text"])

    state["summary"] = response or ""

    return state
