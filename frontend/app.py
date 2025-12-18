from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

BACKEND_URL = "http://backend:5000/compute"


# ---------- POST API (original, for curl/Postman) ----------
@app.route("/calc", methods=["POST"])
def calc():
    data = request.get_json()
    resp = requests.post(BACKEND_URL, json=data)
    return jsonify(resp.json()), resp.status_code


# ---------- GET API (NEW, for browser demo) ----------
@app.route("/calc", methods=["GET"])
def calc_browser():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)

    if a is None or b is None:
        return "Usage: /calc?a=10&b=2", 400

    resp = requests.post(BACKEND_URL, json={"a": a, "b": b})
    return jsonify(resp.json()), resp.status_code


@app.route("/")
def index():
    return """
    <h2>Frontend running</h2>
    <p>Try:</p>
    <code>http://localhost:8080/calc?a=10&b=2</code>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
