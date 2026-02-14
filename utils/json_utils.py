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
        cleaned = raw_text.strip()

        # Handle Markdown code blocks
        if "```" in cleaned:
            # Extract content between triple backticks
            parts = cleaned.split("```")
            if len(parts) >= 3:
                # The content is usually in the second part (between the first two ``` )
                cleaned = parts[1]
                # Remove language identifier if present (e.g., "json\n")
                if cleaned.startswith("json"):
                    cleaned = cleaned[4:].strip()
                elif "\n" in cleaned:
                    # If there's a newline, the first word might be the language tag
                    first_line = cleaned.split("\n")[0].strip()
                    if first_line.isalpha() and len(first_line) < 10:
                        cleaned = "\n".join(cleaned.split("\n")[1:])
            else:
                # Fallback: just remove backticks if splitting didn't work as expected
                cleaned = cleaned.replace("```", "")

        cleaned = cleaned.strip()
        
        # Final attempt to find the JSON object if there's still noise
        if not cleaned.startswith("{") and "{" in cleaned:
            start_index = cleaned.find("{")
            end_index = cleaned.rfind("}")
            if start_index != -1 and end_index != -1:
                cleaned = cleaned[start_index : end_index + 1]

        return json.loads(cleaned)

    except (json.JSONDecodeError, IndexError) as e:
        logger.warning(f"JSON parsing failed: {e}. Raw text: {raw_text[:100]}...")
        return None
