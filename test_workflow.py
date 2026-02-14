"""
Quick test script to verify the workflow works.
"""

from main import run_workflow

# Read test article
with open("test_article.txt", "r", encoding="utf-8") as f:
    article_text = f.read()

print(f"Article word count: {len(article_text.split())}")
print("\nRunning workflow...\n")

# Run the workflow
result = run_workflow(article_text)

print("\n" + "="*50)
print("RESULT")
print("="*50)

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
