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

    if not state["summary"]:
        state["retry_summary"] += 1

        if state["retry_summary"] <= 2:
            return "retry_summary"

        state["error"] = "Summary generation failed"
        return END

    if word_count(state["summary"]) > 160:
        state["retry_summary"] += 1

        if state["retry_summary"] <= 2:
            return "retry_summary"

        state["error"] = "Summary too long"
        return END

    return "summary_valid"
