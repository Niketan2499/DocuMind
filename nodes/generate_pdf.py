"""
Node: Generate PDF Report
"""

from state import ArticleState
from utils.pdf_utils import create_pdf


def generate_pdf(state: ArticleState) -> ArticleState:
    """
    Generate PDF report from metadata and summary.
    """

    metadata = state["metadata"] or {}

    pdf_content = f"""
    Article Summary Report

    Author: {metadata.get("author", "N/A")}
    Date: {metadata.get("published_date", "N/A")}
    Topic: {metadata.get("topic", "N/A")}

    Summary:
    {state["summary"]}
    """

    pdf_path = create_pdf(pdf_content, base_name=state["source_filename"])

    state["pdf_path"] = pdf_path

    return state
