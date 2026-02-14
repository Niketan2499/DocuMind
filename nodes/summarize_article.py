"""
Node: Summarize Article using LLM
"""

from state import ArticleState
from services.llm_service import LLMService


llm_service = LLMService()


def summarize_article(state: ArticleState):
    """
    Generate summary of article.
    """

    prompt = f"""Summarize the following article in:
- 5 bullet points
- Maximum 150 words total
- Simple English

Article text:
{state["text"]}

Summary:"""

    response = llm_service.generate(prompt)

    return {"summary": response or ""}
