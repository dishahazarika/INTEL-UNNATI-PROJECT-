from flask import Flask, request, render_template, redirect, url_for, send_file
from werkzeug.utils import secure_filename
from ocr import extract_text_from_file
from nlp import extract_entities
from form_mapper import map_to_form
import os

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXT = {'png','jpg','jpeg','pdf'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('document')
    if not f:
        return 'No file provided', 400
    filename = secure_filename(f.filename)
    path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    f.save(path)

    # OCR
    text = extract_text_from_file(path)

    # NER
    entities = extract_entities(text)

    # Map to form
    mapped = map_to_form(entities, template='generic_id')

    return render_template('review.html', extracted=entities, mapped=mapped, text=text)

@app.route('/download', methods=['POST'])
def download():
    # For demo: accept edited fields and return JSON-like text
    data = dict(request.form)
    return render_template('result.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)
