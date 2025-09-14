import os
from flask import Flask, request, render_template, jsonify
from werkzeug.utils import secure_filename
import data_work as data 

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # Создаст папку, если её нет
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ALLOWED_EXTENSIONS'] = {'txt'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def process_text(text, processing_option, other_option):
    link = os.getenv(processing_option, "")  # Предотвращает None
    text = text.replace('\n', '')
    processed_text = []

    # Проверяем, существует ли модуль data_work и функции
    try:
        text = data.clean(text)
        text = data.quote_sort(text)
        text = data.url_coding(text)
    except AttributeError:
        return "Ошибка: не найдены функции в data_work.py", 500

    for word in text:
        processed_text.append(link + word + '\n')
    return processed_text


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process-text', methods=['POST'])
def process_text_request():
    data = request.get_json()
    if not data or 'text' not in data or 'processingOption' not in data:
        return jsonify({'error': 'Invalid request'}), 400

    text = data['text']
    processing_option = data['processingOption']
    other_option = data.get('otherOption', '')

    processed_text = process_text(text, processing_option, other_option)
    return jsonify({'processedText': processed_text})


@app.route('/save-file', methods=['POST'])
def save_file():
    data = request.get_json()
    if not data or 'filename' not in data or 'text' not in data:
        return jsonify({'error': 'Invalid request'}), 400

    file_path = os.path.join(UPLOAD_FOLDER, secure_filename(data['filename']))
    with open(file_path, 'w', encoding="utf-8") as f:
        for word in data['text']:
            f.write(word)

    return jsonify({'message': 'File saved', 'filepath': file_path})


if __name__ == '__main__':
    app.run(debug=True)
