"""
LangGraph wiring for Article Summarization workflow.
"""

from langgraph.graph import StateGraph, END

from state import ArticleState

# Nodes
from nodes.validate_input import validate_input
from nodes.extract_metadata import extract_metadata
from nodes.validate_metadata import validate_metadata
from nodes.summarize_article import summarize_article
from nodes.validate_summary import validate_summary
from nodes.generate_pdf import generate_pdf


def build_graph():
    """
    Build and compile the LangGraph workflow.

    Returns:
        Compiled LangGraph application.
    """

    # Initialize graph with state schema
    graph = StateGraph(ArticleState)

    # -----------------------
    # Add Nodes
    # -----------------------
    graph.add_node("validate_input", validate_input)
    graph.add_node("extract_metadata", extract_metadata)
    graph.add_node("validate_metadata", validate_metadata)
    graph.add_node("summarize", summarize_article)
    graph.add_node("validate_summary", validate_summary)
    graph.add_node("generate_pdf", generate_pdf)

    # -----------------------
    # Set Entry Point
    # -----------------------
    graph.set_entry_point("validate_input")

    # -----------------------
    # Normal Flow Edges
    # -----------------------
    graph.add_edge("validate_input", "extract_metadata")
    graph.add_edge("extract_metadata", "validate_metadata")
    graph.add_edge("summarize", "validate_summary")
    graph.add_edge("generate_pdf", END)

    # -----------------------
    # Conditional Edges
    # -----------------------

    # Metadata Validation Routing
    graph.add_conditional_edges(
        "validate_metadata",
        lambda state: validate_metadata(state),
        {
            "retry_metadata": "extract_metadata",
            "metadata_valid": "summarize",
            END: END,
        },
    )

    # Summary Validation Routing
    graph.add_conditional_edges(
        "validate_summary",
        lambda state: validate_summary(state),
        {
            "retry_summary": "summarize",
            "summary_valid": "generate_pdf",
            END: END,
        },
    )

    return graph.compile()
