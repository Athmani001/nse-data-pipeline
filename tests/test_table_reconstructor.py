from pathlib import Path

from extract.ocr_reader import OCRReader
from transform.table_reconstructor import reconstruct_table

# Initialize OCR
ocr = OCRReader()

# Image to process
image = Path("data/raw/images/17-JUL-26/page_1.png")

# Run OCR with bounding boxes
results = ocr.reader.readtext(
    str(image),
    detail=1
)

# Reconstruct the table
df = reconstruct_table(results)

# Display first 30 rows
print("=" * 80)
print(df.head(30))
print("=" * 80)

# Save for inspection
output = Path("data/processed/page1_reconstructed.csv")
output.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output, index=False)

print(f"\nSaved reconstructed table to {output}")