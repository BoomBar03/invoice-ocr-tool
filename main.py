import pytesseract
from pdf2image import convert_from_path
from PIL import Image
from spire.ocr import *
import re
import json
import os


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


PDF_FOLDER = "invoice"      # Folder containing PDF invoices
OUTPUT_FILE = "outputs.json"         # JSON file to save the extracted data
TEMP_IMG_FOLDER = "extracted"       # Temporary folder to store images (created from PDFs)

os.makedirs(TEMP_IMG_FOLDER, exist_ok=True)

invoices_data = []

# Function to extract text from each PDF by converting it into images
def extract_text_from_pdf(pdf_path):
    # Convert PDF to images using Poppler
    images = convert_from_path(pdf_path, poppler_path=r"C:\Users\Elisa\Desktop\Release-24.08.0-0\poppler-24.08.0\Library\bin")
    full_text = ""
    for i, image in enumerate(images):
        img_path = os.path.join(TEMP_IMG_FOLDER, f"page_{i}.png")
        image.save(img_path, "PNG")

        # Apply OCR on the image
        text = pytesseract.image_to_string(Image.open(img_path))
        full_text += text + "\n"
    return full_text

# Function to extract structured invoice data from plain OCR text
def extract_invoice_data(text):
     # Matches something like "Invoice #: INV-1001"
    invoice_number = re.search(r"Invoice\s*#?:?\s*(\w+-?\d+)", text, re.IGNORECASE)

     # Extract invoice date in format yyyy-mm-dd
    date = re.search(r"Date\s*[:\-]?\s*(\d{4}-\d{2}-\d{2})", text)

    # Extract all dollar amounts like 1200.00, 15.00, etc.
    line_totals = re.findall(r"\$?(\d+\.\d{2})", text)  #extragem toate liniile

    try:
        # Extract last 4 values (3 item totals + 1 final total)
        item_totals = list(map(float, line_totals[-4:-1]))  #ultimele 3 sunt produse?
        total_val = float(line_totals[-1])
        subtotal_val = sum(item_totals)
        #punem tax just in case
        tax_val = 0.0
    except:
        subtotal_val = tax_val = total_val = 0.0 

    valid = round(subtotal_val + tax_val, 2) == round(total_val, 2) 
    return {
        "invoice_number": invoice_number.group(1) if invoice_number else "UNKNOWNN",
        "date": date.group(1) if date else "UNKNOWN",
        "subtotal": subtotal_val,
        "tax": tax_val,
        "total": total_val,
        "valid_total": valid
    }

# Main function to process all PDFs from the folder
def process_pdfs():
    for file_name in os.listdir(PDF_FOLDER):
        if file_name.lower().endswith(".pdf"):
            print(f"Processing {file_name}...")
            pdf_path = os.path.join(PDF_FOLDER, file_name)
            # OCR text extraction
            text = extract_text_from_pdf(pdf_path)

            # Extract fields from OCR text
            invoice_data = extract_invoice_data(text)

            # Append to global results list
            invoices_data.append(invoice_data)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(invoices_data, f, indent=2)
    print(f"\n Datele au fost salvate in {OUTPUT_FILE}")

if __name__ == "__main__":
    process_pdfs()
