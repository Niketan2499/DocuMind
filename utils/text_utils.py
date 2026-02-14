"""
Text-related utility functions.
"""

from typing import Optional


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
