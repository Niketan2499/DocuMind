"""
LLM service abstraction layer for Gemini Flash model.

Handles:
- Environment configuration
- Safe invocation
- Exception handling
- Clean separation from workflow logic
"""

import os
import logging
from typing import Optional

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)


class LLMService:
    """
    Service class responsible for interacting with Gemini Flash model.
    """

    def __init__(self) -> None:
        """
        Initialize Gemini client using environment variables.
        """
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY is not set in environment variables.")

        self.client = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.2,
            google_api_key=api_key,
        )

    def generate(self, prompt: str) -> Optional[str]:
        """
        Send prompt to Gemini and return response text.

        Args:
            prompt (str): Input prompt

        Returns:
            Optional[str]: Model response or None on failure
        """
        if not prompt:
            logger.warning("Empty prompt provided to LLM.")
            return None

        try:
            response = self.client.invoke(
                [HumanMessage(content=prompt)]
            )

            if not response or not response.content:
                logger.warning("Empty response received from Gemini.")
                return None

            # Handle both string and list content types
            content = response.content
            if isinstance(content, list):
                text_parts = []
                for part in content:
                    if isinstance(part, str):
                        text_parts.append(part)
                    elif isinstance(part, dict) and "text" in part:
                        text_parts.append(part["text"])
                    elif hasattr(part, "text"):
                        text_parts.append(getattr(part, "text"))
                    else:
                        text_parts.append(str(part))
                content = "".join(text_parts)
            
            return content.strip() if content else None

        except Exception as e:
            logger.error(f"Gemini call failed: {e}")
            return None
