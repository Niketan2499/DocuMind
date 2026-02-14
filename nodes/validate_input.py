"""
Node: Validate Input
"""

from langgraph.graph import END
from state import ArticleState
from utils.text_utils import word_count


def validate_input(state: ArticleState):
    """
    Validate the input article text before calling LLM.
    """

    if not state["text"] or not state["text"].strip():
        state["error"] = "Input text is empty"
        return END

    if word_count(state["text"]) < 200:
        state["error"] = "Article too short"
        return END

    return state
