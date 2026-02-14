"""
Node: Extract Metadata using LLM
"""

from state import ArticleState
from services.llm_service import LLMService
from utils.json_utils import safe_parse_json
from prompts.templates import METADATA_EXTRACTION_PROMPT

llm_service = LLMService()


def extract_metadata(state: ArticleState):
    """
    Call LLM to extract metadata from article.
    """

    prompt = METADATA_EXTRACTION_PROMPT.format(text=state["text"])

    response = llm_service.generate(prompt)

    parsed = safe_parse_json(response) if response else None

    return {"metadata": parsed}
