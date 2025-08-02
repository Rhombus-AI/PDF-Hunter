import fitz  # PyMuPDF
import os

def get_pdf_files(input_path):
    if os.path.isdir(input_path):
        return [os.path.join(input_path, f) for f in os.listdir(input_path) if f.lower().endswith('.pdf')]
    elif input_path.lower().endswith('.pdf'):
        return [input_path]
    else:
        return []

def extract_text_from_pdf(pdf_path, max_pages=None, min_words=10, logger=None):
    doc = fitz.open(pdf_path)
    pages = []
    for i, page in enumerate(doc):
        if max_pages and i >= max_pages:
            break
        text = page.get_text()
        if len(text.split()) < min_words:
            if logger:
                logger.info(f"Skipping page {i+1} (too few words)")
            continue
        pages.append(text)
    doc.close()
    return pages