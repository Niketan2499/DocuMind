"""
Application entry point for Article Summarization workflow.
"""

import logging
from typing import Dict, Any

from graph import build_graph
from state import ArticleState


def setup_logging() -> None:
    """
    Configure application-wide logging.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )


def create_initial_state(user_input: str) -> ArticleState:
    """
    Create initial state object.

    Args:
        user_input (str): Raw article text.

    Returns:
        ArticleState: Initialized state.
    """
    return {
        "text": user_input,
        "metadata": {},
        "summary": "",
        "retry_metadata": 0,
        "retry_summary": 0,
        "pdf_path": "",
        "error": "",
    }


def run_workflow(user_input: str) -> Dict[str, Any]:
    """
    Execute the LangGraph workflow.

    Args:
        user_input (str): Article text.

    Returns:
        Dict[str, Any]: Final workflow state.
    """
    app = build_graph()
    initial_state = create_initial_state(user_input)

    final_state = app.invoke(initial_state)

    return final_state


def main():
    """
    Main execution function.
    """

    setup_logging()

    print("\n📄 Enter your article text (minimum 200 words):\n")
    user_input = input()

    result = run_workflow(user_input)

    print("\n---------------- RESULT ----------------\n")

    if result.get("error"):
        print(f"❌ Failed: {result['error']}")
    else:
        print("✅ Success!\n")
        print("Metadata:")
        print(result.get("metadata"))
        print("\nSummary:")
        print(result.get("summary"))
        print("\nPDF Generated At:")
        print(result.get("pdf_path"))


if __name__ == "__main__":
    main()
