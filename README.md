#  Invoice OCR Extractor (Python)

This tool extracts structured data from scanned or digital PDF invoices using OCR (Optical Character Recognition).

---

##  Features

- Reads PDF invoices (from different vendors)
- Converts them into images using `pdf2image`
- Applies OCR using Tesseract to extract raw text
- Extracts:
  - Invoice number
  - Invoice date
  - Subtotal, tax (if present), total
- Validates invoice total using the rule: `total = subtotal + tax`
- Outputs a clean JSON file for accounting system use

---

##  Developer Notes

- Due to the time constraint of the challenge, the code was written and tested during a recorded screen session.
- Tesseract OCR was installed and configured immediately after the recording, as it required a separate system setup.
- Additional comments and clean-up were added after the recording for better code clarity and structure.
- Some invoice formats may not be fully parsed correctly depending on OCR accuracy and PDF layout.



