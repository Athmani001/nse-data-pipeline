from pathlib import Path

from extract.ocr_reader import OCRReader

ocr = OCRReader()

image = Path("data/raw/images/17-JUL-26/page_1.png")

text = ocr.extract_text(image)

print("=" * 80)
print(text)
print("=" * 80)