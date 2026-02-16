import logging
import os
from typing import Dict, Any

from graph import build_graph
from state import ArticleState
from utils.text_utils import read_file_content


def setup_logging() -> None:
    """
    Configure application-wide logging.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )


def create_initial_state(user_input: str, source_filename: str = "article") -> ArticleState:
    """
    Create initial state object.

    Args:
        user_input (str): Raw article text.
        source_filename (str): Name of the source file.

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
        "source_filename": source_filename,
        "error": "",
    }


def run_workflow(user_input: str, source_filename: str = "article") -> Dict[str, Any]:
    """
    Execute the LangGraph workflow.

    Args:
        user_input (str): Article text.
        source_filename (str): Name of the source file.

    Returns:
        Dict[str, Any]: Final workflow state.
    """
    app = build_graph()
    initial_state = create_initial_state(user_input, source_filename)

    final_state = app.invoke(initial_state)

    return final_state


def main():
    """
    Main execution function.
    """

    setup_logging()

    print("\n📄 Enter the path to your article file (.txt or .pdf):\n")
    file_path = input().strip()

    # Remove quotes if user copied path with quotes
    if (file_path.startswith('"') and file_path.endswith('"')) or \
       (file_path.startswith("'") and file_path.endswith("'")):
        file_path = file_path[1:-1]

    try:
        print(f"Reading file: {file_path}...")
        article_text = read_file_content(file_path)
        
        if not article_text.strip():
            print("❌ Error: The file appears to be empty.")
            return

        # Extract filename without extension
        source_filename = os.path.splitext(os.path.basename(file_path))[0]

        result = run_workflow(article_text, source_filename)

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

    except Exception as e:
        print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()

