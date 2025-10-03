# app.py — minimal Flask app (foreground friendly)
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello — Flask running in foreground!"

@app.route("/echo", methods=["POST"])
def echo():
    data = request.get_json(silent=True) or {"msg": "no json"}
    return jsonify({"you_sent": data})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    # host 0.0.0.0 makes the app listen on all interfaces (so external machines can connect)
    app.run(host="0.0.0.0", port=port, debug=True)
