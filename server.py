from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from database import init_db, increment_visitor, save_message, get_messages, get_visitor_count

app = Flask(__name__)
CORS(app)

# Load environment variables
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-secret-key')

# Serve static files
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/admin.html')
def admin():
    return send_from_directory('.', 'admin.html')

@app.route('/style.css')
def style():
    return send_from_directory('.', 'style.css')

@app.route('/script.js')
def script():
    return send_from_directory('.', 'script.js')

@app.route('/images/<path:filename>')
def images(filename):
    return send_from_directory('images', filename)

# API endpoints
@app.route('/api/visitor', methods=['GET'])
def visitor():
    count = increment_visitor()
    return jsonify({'count': count})

@app.route('/api/contact', methods=['POST'])
def contact():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    if not all([name, email, message]):
        return jsonify({'message': 'All fields are required'}), 400
    save_message(name, email, message)
    return jsonify({'message': 'Message sent successfully'})

@app.route('/api/messages', methods=['GET'])
def messages():
    msgs = get_messages()
    return jsonify({'messages': msgs})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)