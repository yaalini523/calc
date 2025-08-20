from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
stored_data = {}


SERVER_B_URL = 'http://server_b:5001/calculate'

# GET: Show current values or default
@app.route('/calc', methods=['GET'])
def get_calc():
    if 'a' not in stored_data or 'b' not in stored_data:
        return jsonify({'message': 'No input values set. Use POST or PUT to provide a and b.'}), 400
    return jsonify(stored_data)

# POST: Create new a and b, send to Server B
@app.route('/calc', methods=['POST'])
def create_calc():
    data = request.get_json()
    try:
        a = float(data['a'])
        b = float(data['b'])
        stored_data['a'] = a
        stored_data['b'] = b
        response = requests.post(SERVER_B_URL, json={'a': a, 'b': b})
        return jsonify(response.json())
    except (KeyError, TypeError, ValueError):
        return jsonify({'error': 'Please provide numeric a and b in JSON.'}), 400

# PUT: Update one or both values of a or b
@app.route('/calc', methods=['PUT'])
def update_calc():
    if not stored_data:
        return jsonify({'error': 'No existing data. Use POST first.'}), 400
    data = request.get_json()
    try:
        if 'a' in data:
            stored_data['a'] = float(data['a'])
        if 'b' in data:
            stored_data['b'] = float(data['b'])
        response = requests.post(SERVER_B_URL, json=stored_data)
        return jsonify(response.json())
    except (TypeError, ValueError):
        return jsonify({'error': 'a and b must be numeric.'}), 400

# DELETE: Clear values
@app.route('/calc', methods=['DELETE'])
def delete_calc():
    stored_data.clear()
    return jsonify({'message': 'Stored values cleared.'})

@app.route('/')
def home():
    return "Server A: Use /calc with GET, POST, PUT, DELETE"

if __name__ == '__main__':
    #app.run(port=5000, debug=True)
    app.run(host="0.0.0.0", port=5000, debug=True)
