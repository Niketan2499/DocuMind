"""
Node: Validate Extracted Metadata
"""

from langgraph.graph import END
from state import ArticleState


REQUIRED_FIELDS = ["author", "published_date", "topic"]


def validate_metadata(state: ArticleState):
    """
    Validate extracted metadata.
    Handles retry logic.
    """
    updates = {}
    
    if state["metadata"] is None:
        updates["retry_metadata"] = state["retry_metadata"] + 1
        
        if updates["retry_metadata"] > 2:
            updates["error"] = "Metadata extraction failed"
    else:
        for field in REQUIRED_FIELDS:
            if field not in state["metadata"]:
                updates["retry_metadata"] = state["retry_metadata"] + 1
                
                if updates["retry_metadata"] > 2:
                    updates["error"] = "Missing metadata fields"
                break
    
    return updates


def route_metadata_validation(state: ArticleState):
    """
    Route based on metadata validation result.
    Returns the next node name.
    """
    if state["metadata"] is None:
        if state["retry_metadata"] <= 2:
            return "retry_metadata"
        return END
    
    for field in REQUIRED_FIELDS:
        if field not in state["metadata"]:
            if state["retry_metadata"] <= 2:
                return "retry_metadata"
            return END
    
    return "metadata_valid"
