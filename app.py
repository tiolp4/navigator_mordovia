import sys
import os
import threading
import webbrowser

from flask import Flask, render_template, request, jsonify
from benefits import find_benefits


def _res(rel):
    """Resolve path for both dev and PyInstaller bundle."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)


app = Flask(__name__,
            template_folder=_res('templates'),
            static_folder=_res('static'))


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/match', methods=['POST'])
def match_benefits():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data'}), 400
    return jsonify(find_benefits(data))


def _open_browser():
    import time
    time.sleep(1.3)
    webbrowser.open('http://127.0.0.1:5000')


if __name__ == '__main__':
    bundled = hasattr(sys, '_MEIPASS')
    if bundled:
        threading.Thread(target=_open_browser, daemon=True).start()
    print('=' * 50)
    print('  Навигатор субсидий')
    print('  http://127.0.0.1:5000')
    print('  Закройте это окно, чтобы остановить сервер')
    print('=' * 50)
    app.run(host='127.0.0.1', port=5000, debug=not bundled, use_reloader=False)
