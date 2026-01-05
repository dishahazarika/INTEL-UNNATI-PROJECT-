# AI_Form_Filler

Minimal scaffold of the AI-Powered Form Filling Assistant for PyCharm.

Run instructions (local dev):
1. Create a virtualenv and activate it.
2. Install Python dependencies:
   pip install -r requirements.txt
3. Install system packages:
   - tesseract OCR binary (e.g., apt: sudo apt install tesseract-ocr)
   - poppler-utils (for pdf2image)
4. Download spaCy model:
   python -m spacy download en_core_web_sm
5. Run the app:
   python app.py

This scaffold is for development and demo only. See docs/ for design and benchmarks.
