"""
Node: Extract Metadata using LLM
"""

from state import ArticleState
from services.llm_service import LLMService
from utils.json_utils import safe_parse_json


llm_service = LLMService()


def extract_metadata(state: ArticleState):
    """
    Call LLM to extract metadata from article.
    """

    prompt = f"""You are a metadata extraction expert. Extract information from the article below.
Return ONLY valid JSON. START with {{ and END with }} - NO markdown backticks, NO explanation, NO other text.

Fields to extract:
- author
- published_date
- topic

Article text:
{state["text"]}

JSON:"""

    response = llm_service.generate(prompt)

    parsed = safe_parse_json(response) if response else None

    return {"metadata": parsed}
