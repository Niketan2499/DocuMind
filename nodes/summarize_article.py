"""
Node: Summarize Article using LLM
"""

from state import ArticleState
from services.llm_service import LLMService

from prompts.templates import ARTICLE_SUMMARIZATION_PROMPT

llm_service = LLMService()


def summarize_article(state: ArticleState):
    """
    Generate summary of article.
    """

    prompt = ARTICLE_SUMMARIZATION_PROMPT.format(text=state["text"])

    response = llm_service.generate(prompt)

    return {"summary": response or ""}
