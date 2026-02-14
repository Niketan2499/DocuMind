"""
Utility functions for safe JSON parsing.
"""

import json
import logging
from typing import Any, Dict, Optional


logger = logging.getLogger(__name__)


def safe_parse_json(raw_text: str) -> Optional[Dict[str, Any]]:
    """
    Safely parse JSON returned by LLM.

    Args:
        raw_text (str): Raw LLM output.

    Returns:
        Optional[Dict[str, Any]]: Parsed JSON or None if invalid.
    """
    if not raw_text:
        return None

    try:
        # Sometimes LLM wraps JSON in markdown code blocks
        cleaned = raw_text.strip()

        if cleaned.startswith("```"):
            cleaned = cleaned.split("```")[1]

        return json.loads(cleaned)

    except json.JSONDecodeError as e:
        logger.warning(f"JSON parsing failed: {e}")
        return None
