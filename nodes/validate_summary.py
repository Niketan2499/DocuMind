"""
Node: Validate Summary
"""

from langgraph.graph import END
from state import ArticleState
from utils.text_utils import word_count


def validate_summary(state: ArticleState):
    """
    Validate summary output.
    Handles retry logic.
    """
    updates = {}
    
    if not state["summary"]:
        updates["retry_summary"] = state["retry_summary"] + 1
        
        if updates["retry_summary"] > 2:
            updates["error"] = "Summary generation failed"
    
    elif word_count(state["summary"]) > 160:
        updates["retry_summary"] = state["retry_summary"] + 1
        
        if updates["retry_summary"] > 2:
            updates["error"] = "Summary too long"
    
    return updates


def route_summary_validation(state: ArticleState):
    """
    Route based on summary validation result.
    Returns the next node name.
    """
    if not state["summary"]:
        if state["retry_summary"] <= 2:
            return "retry_summary"
        return END
    
    if word_count(state["summary"]) > 160:
        if state["retry_summary"] <= 2:
            return "retry_summary"
        return END
    
    return "summary_valid"
