article_summarizer/
│
├── main.py
├── graph.py
├── state.py
│
├── nodes/
│   ├── __init__.py
│   ├── validate_input.py
│   ├── extract_metadata.py
│   ├── validate_metadata.py
│   ├── summarize_article.py
│   ├── validate_summary.py
│   └── generate_pdf.py
│
├── services/
│   ├── __init__.py
│   └── llm_service.py
│
├── utils/
│   ├── __init__.py
│   ├── json_utils.py
│   ├── pdf_utils.py
│   └── text_utils.py
│
├── downloads/
│
├── .env
└── requirements.txt
