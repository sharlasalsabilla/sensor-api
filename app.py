from flask import Flask, jsonify

app = Flask(__name__)

@app.get('/sensor')
def get_sensor():
    data = [
        {"id": 1, "kelembapan": 65},
        {"id": 2, "kelembapan": 70},
        {"id": 3, "kelembapan": 58},
        {"id": 4, "kelembapan": 72},
        {"id": 5, "kelembapan": 63},
    ]
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
