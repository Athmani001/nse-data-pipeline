from pathlib import Path

from extract.pdf_to_images import pdf_to_images

pdf = Path("data/raw/17-JUL-26.pdf")

images = pdf_to_images(pdf)

for image in images:
    print(image)