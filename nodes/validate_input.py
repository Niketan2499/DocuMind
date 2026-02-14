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
    updates = {}
    
    if not state["text"] or not state["text"].strip():
        updates["error"] = "Input text is empty"
    elif word_count(state["text"]) < 200:
        updates["error"] = "Article too short"
    
    return updates


def route_input_validation(state: ArticleState):
    """
    Route based on input validation result.
    Returns the next node name.
    """
    if state.get("error"):
        return END
    
    return "extract_metadata"
