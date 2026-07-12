"""
Project configuration.
"""

from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
ARCHIVE_DATA_DIR = DATA_DIR / "archive"

# Logs
LOG_DIR = BASE_DIR / "logs"

# Database
DATABASE_DIR = BASE_DIR / "database"

# Documentation
DOCS_DIR = BASE_DIR / "docs"

# NSE
NSE_BASE_URL = "https://www.nse.co.ke/wp-content/uploads/"