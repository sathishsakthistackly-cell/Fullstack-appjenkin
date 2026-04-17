from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

data = []

@app.route('/')
def home():
    return jsonify({"message": "Backend running"})

@app.route('/add', methods=['POST'])
def add():
    item = request.json.get('item')
    data.append(item)
    return jsonify(data)

@app.route('/get')
def get_data():
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
