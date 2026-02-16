"""
Centralized storage for LLM prompt templates.
"""

METADATA_EXTRACTION_PROMPT = """You are a metadata extraction expert. Extract information from the article below.
Return ONLY valid JSON. START with {{ and END with }} - NO markdown backticks, NO explanation, NO other text.

Fields to extract:
- author (null if not found)
- published_date (null if not found)
- topic (If not explicitly mentioned, ANALYZE the content and provide a concise 1-3 word topic)

Article text:
{text}

JSON:"""

ARTICLE_SUMMARIZATION_PROMPT = """Summarize the following article in:
- 5 bullet points
- Maximum 150 words total
- Simple English

Article text:
{text}

Summary:"""
