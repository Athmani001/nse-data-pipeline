"""
Inspect an NSE PDF before extracting tables.
"""

import pdfplumber
from pathlib import Path


def inspect_pdf(pdf_path: Path):
    """
    Prints useful information about the PDF.
    """

    with pdfplumber.open(pdf_path) as pdf:

        print("=" * 60)
        print(f"Pages: {len(pdf.pages)}")
        print("=" * 60)

        for page_number, page in enumerate(pdf.pages, start=1):

            print(f"\nPage {page_number}")

            text = page.extract_text()

            if text:
                print(text[:500])  # First 500 characters
            else:
                print("No text found.")