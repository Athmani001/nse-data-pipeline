"""
Project configuration module.

Loads environment variables from the .env file and makes them
available throughout the application.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# ==========================================
# NSE
# ==========================================

NSE_BASE_URL = os.getenv("NSE_BASE_URL")

# ==========================================
# Directories
# ==========================================

RAW_DATA_DIR = BASE_DIR / os.getenv("RAW_DATA_DIR")

PROCESSED_DATA_DIR = BASE_DIR / os.getenv("PROCESSED_DATA_DIR")

ARCHIVE_DIR = BASE_DIR / os.getenv("ARCHIVE_DIR")

# ==========================================
# Database
# ==========================================

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}