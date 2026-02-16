import os
from typing import Optional
from PyPDF2 import PdfReader


def word_count(text: Optional[str]) -> int:
    """
    Calculate the number of words in a given text.

    Args:
        text (Optional[str]): Input text.

    Returns:
        int: Number of words.
    """
    if not text:
        return 0

    return len(text.strip().split())


def read_file_content(file_path: str) -> str:
    """
    Read text content from a file (.txt or .pdf).

    Args:
        file_path (str): Path to the file.

    Returns:
        str: Extracted text content.

    Raises:
        ValueError: If file format is not supported.
        FileNotFoundError: If file doesn't exist.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    _, ext = os.path.splitext(file_path.lower())

    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    elif ext == ".pdf":
        text = ""
        reader = PdfReader(file_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    else:
        raise ValueError(f"Unsupported file format: {ext}. Only .txt and .pdf are supported.")

