from docx import Document
from datetime import datetime
import os


def create_word_report(content):

    # Create output folder if it doesn't exist
    os.makedirs("output", exist_ok=True)

    doc = Document()

    # Title
    doc.add_heading(
        "Business Analysis Report",
        level=1
    )

    # Date
    doc.add_paragraph(
        f"Generated Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    # Add AI generated content
    doc.add_heading(
        "Analysis Details",
        level=2
    )

    doc.add_paragraph(content)


    file_path = "output/Business_Analysis_Report.docx"


    doc.save(file_path)


    return file_path