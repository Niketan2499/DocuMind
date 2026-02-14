
"""
PDF generation utilities.
"""

import os
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import ListFlowable, ListItem
from reportlab.lib.styles import ParagraphStyle


def create_pdf(content: str, output_dir: str = "downloads") -> str:
    """
    Create a PDF file from given content.

    Args:
        content (str): Text content for PDF.
        output_dir (str): Directory to store PDFs.

    Returns:
        str: Path to generated PDF.
    """

    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"article_report_{timestamp}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []

    for line in content.split("\n"):
        elements.append(Paragraph(line, styles["Normal"]))
        elements.append(Spacer(1, 8))

    doc.build(elements)

    return file_path
