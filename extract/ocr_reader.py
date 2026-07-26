"""
Extract text from images using EasyOCR.
"""

from pathlib import Path
import easyocr

from utils.logger import logger


class OCRReader:
    """
    Wrapper around EasyOCR.
    """

    def __init__(self):
        logger.info("Loading EasyOCR model...")
        self.reader = easyocr.Reader(
            ["en"],
            gpu=False
        )
        logger.info("EasyOCR model loaded.")

    def extract_text(self, image_path: Path) -> str:
        """
        Extract text from an image.

        Args:
            image_path: Path to image.

        Returns:
            Extracted text.
        """

        logger.info(f"Reading {image_path.name}")

        results = self.reader.readtext(
            str(image_path),
            detail=1
        )

        text = "\n".join(results)

        logger.info(f"Extracted {len(results)} text blocks.")

        return text