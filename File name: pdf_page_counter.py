
import os
from pypdf import PdfReader

def count_pdf_pages():
    file_path = input("Enter PDF file path: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("Error: PDF file not found!")
        return

    try:
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            print("This PDF is password protected.")
            return

        total_pages = len(reader.pages)

        print("\n===== PDF DETAILS =====")
        print("File Name:", os.path.basename(file_path))
        print("Total Pages:", total_pages)
        print("PDF Status: Successfully Read")

    except Exception as error:
        print("Unable to read PDF:", error)

count_pdf_pages()
