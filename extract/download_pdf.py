"""
Downloads the daily NSE Market Statistics PDF.
"""

from pathlib import Path

import requests

from config.config import NSE_BASE_URL, RAW_DATA_DIR
from utils.helpers import is_trading_day, generate_pdf_filename
from utils.logger import logger


def download_pdf() -> Path | None:
    """
    Downloads today's NSE Market Statistics PDF.

    Returns:
        Path to the downloaded PDF, or None if today is not a trading day.
    """

    # Skip weekends
    if not is_trading_day():
        logger.info("Today is not a trading day. Pipeline skipped.")
        return None

    # Generate today's filename
    file_name = generate_pdf_filename()

    url = NSE_BASE_URL + file_name
    destination = RAW_DATA_DIR / file_name

    logger.info(f"Downloading {url}")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    with open(destination, "wb") as pdf:
        pdf.write(response.content)

    logger.info(f"Saved PDF to {destination}")

    return destination