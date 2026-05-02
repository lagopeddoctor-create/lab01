from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

# 1. ОПРЕДЕЛЯЕМ ПУТИ ПРАВИЛЬНО
# Путь к папке backend (где лежит этот файл)
BACKEND_DIR = os.path.abspath(os.path.dirname(__file__))

# Поднимаемся на один уровень выше (в lab01), чтобы найти папку frontend
BASE_PROJECT_DIR = os.path.dirname(BACKEND_DIR)
FRONTEND_DIR = os.path.join(BASE_PROJECT_DIR, 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR)
CORS(app)

# 2. МАРШРУТЫ ДЛЯ ФРОНТЕНДА
@app.route('/')
def index():
    """Отдает index.html из соседней папки frontend"""
    # Проверка для отладки (выведется в консоль)
    print(f"--- Ищу index.html здесь: {os.path.join(FRONTEND_DIR, 'index.html')}")
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Отдает CSS, JS и другие файлы"""
    return send_from_directory(FRONTEND_DIR, path)

# 3. API МАРШРУТЫ
@app.route('/health')
def health_check():
    return jsonify({'status': 'ok'}), 200

# 4. ЗАПУСК
if __name__ == '__main__':
    # Папку data создаем внутри backend
    data_dir = os.path.join(BACKEND_DIR, 'data')
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    print("=" * 50)
    print(f"СЕРВЕР ЗАПУЩЕН")
    print(f"Адрес: http://localhost:5000")
    print(f"Папка бэкенда: {BACKEND_DIR}")
    print(f"Папка фронтенда: {FRONTEND_DIR}")
    print("=" * 50)

    app.run(debug=True, host='0.0.0.0', port=5000)