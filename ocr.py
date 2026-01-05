import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os

def image_to_text(image_path, lang='eng'):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang=lang)
    return text

def pdf_to_text(pdf_path, lang='eng'):
    pages = convert_from_path(pdf_path, dpi=200)
    texts = []
    for page in pages:
        texts.append(pytesseract.image_to_string(page, lang=lang))
    return '\n'.join(texts)

def extract_text_from_file(path, lang='eng'):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.pdf':
        return pdf_to_text(path, lang=lang)
    else:
        return image_to_text(path, lang=lang)
