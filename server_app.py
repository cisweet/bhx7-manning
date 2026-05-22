from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json, os

app = Flask(__name__)
CORS(app)

DATA_FILE = "shared_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {
        "pickers": {},
        "uph": {},
        "shift_start": "18:30",
        "shift_end": "04:30",
        "last_edited_by": "",
        "last_edited_at": "",
        "low_work_threshold": 2
    }

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/data", methods=["GET"])
def get_data():
    return jsonify(load_data())

@app.route("/data", methods=["POST"])
def post_data():
    incoming = request.get_json()
    data = load_data()
    if "pickers" in incoming:
        data["pickers"] = incoming["pickers"]
    if "uph" in incoming:
        data["uph"] = incoming["uph"]
    if "shift_start" in incoming:
        data["shift_start"] = incoming["shift_start"]
    if "shift_end" in incoming:
        data["shift_end"] = incoming["shift_end"]
    if "low_work_threshold" in incoming:
        data["low_work_threshold"] = incoming["low_work_threshold"]
    if "edited_by" in incoming:
        data["last_edited_by"] = incoming["edited_by"]
    data["last_edited_at"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    save_data(data)
    return jsonify({"status": "ok", "data": data})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
