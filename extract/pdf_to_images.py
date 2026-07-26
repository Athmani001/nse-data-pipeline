"""
Convert PDF pages into high-resolution PNG images.
"""

from pathlib import Path

import fitz  # PyMuPDF

from config.config import RAW_DATA_DIR
from utils.logger import logger


def pdf_to_images(pdf_path: Path, dpi: int = 300) -> list[Path]:
    """
    Convert every page of a PDF into PNG images.

    Args:
        pdf_path: Path to the PDF.
        dpi: Resolution of output images.

    Returns:
        List of image paths.
    """

    logger.info(f"Converting {pdf_path.name} to images...")

    # Create output folder
    output_dir = RAW_DATA_DIR / "images" / pdf_path.stem
    output_dir.mkdir(parents=True, exist_ok=True)

    document = fitz.open(pdf_path)

    image_paths = []

    zoom = dpi / 72
    matrix = fitz.Matrix(zoom, zoom)

    for page_number, page in enumerate(document, start=1):
        pix = page.get_pixmap(matrix=matrix)

        image_path = output_dir / f"page_{page_number}.png"

        pix.save(image_path)

        image_paths.append(image_path)

        logger.info(f"Saved {image_path.name}")

    document.close()

    logger.info(f"Generated {len(image_paths)} images.")

    return image_paths