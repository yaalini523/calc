from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/calculate', methods=['POST'])
def calculate_sum():
    data = request.get_json()
    print("Server B received:", data)
    try:
        a = float(data['a'])
        b = float(data['b'])
        result = a + b
        return jsonify({'a': a, 'b': b, 'result': result})
    except (KeyError, TypeError, ValueError):
        return jsonify({'error': 'Invalid input. Send JSON with numeric a and b.'}), 400

if __name__ == '__main__':
    #app.run(port=5001, debug=True)
    app.run(host="0.0.0.0", port=5001, debug=True)





