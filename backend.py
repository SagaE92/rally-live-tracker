from flask import Flask, request, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

positions = {}

@app.route('/update', methods=['POST'])
def update():
    data = request.get_json()
    if not data or 'id' not in data or 'lat' not in data or 'lon' not in data:
        return jsonify({'error': 'missing fields'}), 400
    positions[data['id']] = {
        'lat': float(data['lat']),
        'lon': float(data['lon']),
        'time': data.get('time', int(time.time() * 1000))
    }
    return jsonify({'ok': True})

@app.route('/positions', methods=['GET'])
def get_positions():
    now = int(time.time() * 1000)
    active = {k: v for k, v in positions.items() if now - v['time'] < 300000}
    return jsonify(active)

@app.route('/')
def index():
    return 'Rally tracker backend running. Use /update and /positions'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
