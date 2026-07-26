from extract.download_pdf import download_pdf
from transform.inspect_pdf import inspect_pdf

pdf = download_pdf()

if pdf:
    metadata = inspect_pdf(pdf)
    print(metadata)