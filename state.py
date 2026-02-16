"""
State definition for the Article Summarization LangGraph workflow.
"""

from typing import TypedDict, Dict, Optional


class ArticleState(TypedDict):
    """
    Shared state across all LangGraph nodes.

    Each node reads and updates this state.
    """

    text: str
    metadata: Optional[Dict[str, str]]
    summary: str
    retry_metadata: int
    retry_summary: int
    pdf_path: str
    source_filename: str
    error: str
