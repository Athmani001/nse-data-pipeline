from datetime import datetime


def is_trading_day() -> bool:
    """Returns True if today is Monday-Friday."""
    return datetime.today().weekday() < 5


def generate_pdf_filename() -> str:
    """Generates today's NSE PDF filename."""
    return datetime.today().strftime("%d-%b-%y").upper() + ".pdf"