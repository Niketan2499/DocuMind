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

    if state["metadata"] is None:
        state["retry_metadata"] += 1

        if state["retry_metadata"] <= 2:
            return "retry_metadata"

        state["error"] = "Metadata extraction failed"
        return END

    for field in REQUIRED_FIELDS:
        if field not in state["metadata"]:
            state["retry_metadata"] += 1

            if state["retry_metadata"] <= 2:
                return "retry_metadata"

            state["error"] = "Missing metadata fields"
            return END

    return "metadata_valid"
