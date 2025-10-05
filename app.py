from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "API Kalkulator Kelembapan Tanah Aktif!"

@app.route('/calculate', methods=['GET'])
def calculate_moisture():
    sensor_value_str = request.args.get('sensor_value', type=str)

    if not sensor_value_str or not sensor_value_str.isdigit():
        return jsonify({"error": "Parameter 'sensor_value' harus berupa angka."}), 400

    sensor_value = int(sensor_value_str)
    MAX_SENSOR_VALUE = 1023

    if sensor_value > MAX_SENSOR_VALUE:
        sensor_value = MAX_SENSOR_VALUE
    if sensor_value < 0:
        sensor_value = 0

    moisture_percentage = 100 * (1 - (sensor_value / MAX_SENSOR_VALUE))

    response = {
        "input_sensor_value": sensor_value,
        "soil_moisture_percentage": round(moisture_percentage, 2)
    }

    return jsonify(response)

if __name__ == '__main__':
    # Gunakan port dari environment variable PORT yang disediakan Render,
    # atau default ke 10000 jika dijalankan lokal.
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)