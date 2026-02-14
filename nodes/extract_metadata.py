"""
Node: Extract Metadata using LLM
"""

from state import ArticleState
from services.llm_service import LLMService
from utils.json_utils import safe_parse_json


llm_service = LLMService()


def extract_metadata(state: ArticleState) -> ArticleState:
    """
    Call LLM to extract metadata from article.
    """

    prompt = """
    Extract the following fields:
    - author
    - published_date
    - topic

    Return valid JSON only.
    """

    response = llm_service.generate(prompt + "\n\n" + state["text"])

    parsed = safe_parse_json(response) if response else None

    state["metadata"] = parsed

    return state
