
import os, json
from flask import Flask, request, jsonify

app = Flask(__name__)
DATA_DIR = "data"
API_KEY = os.getenv("API_KEY", "mysecretkey123")

def validate_key():
    return request.args.get("key") == API_KEY

def load_json(path, fallback):
    if not os.path.exists(path):
        return fallback
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "Lottery API is running", "endpoints": [
        "/health",
        "/predictions_data?game=NY%20win4&key=...",
        "/weekly_report_data?key=...",
        "/glide_weekly_report?key=..."
    ]})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/predictions_data")
def predictions_data():
    if not validate_key(): return jsonify({"error":"Unauthorized"}), 403
    game = request.args.get("game", "NY win4").replace(" ", "_")
    path = os.path.join(DATA_DIR, f"{game}_predictions.json")
    return jsonify(load_json(path, []))

@app.route("/weekly_report_data")
def weekly_report_data():
    if not validate_key(): return jsonify({"error":"Unauthorized"}), 403
    return jsonify(load_json(os.path.join(DATA_DIR, "weekly_report.json"), {"report_data": []}))

@app.route("/glide_weekly_report")
def glide_weekly_report():
    if not validate_key(): return jsonify({"error":"Unauthorized"}), 403
    data = load_json(os.path.join(DATA_DIR, "weekly_report.json"), {"report_data": []})
    return jsonify(data.get("report_data", []))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
