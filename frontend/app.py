"""
Frontend service (Flask) - starter

Purpose:
- Provide a simple HTTP endpoint /calc that forwards computation requests to the backend service.
- In Docker Compose, backend will be available by service name `backend` on port 5001 (student should confirm).
- This service demonstrates inter-service communication inside Compose.

TODOs for students:
- Complete the HTTP forwarding logic
- Handle timeouts and error responses from backend gracefully
- Add basic logging
- In production labs, the frontend may validate input before forwarding
"""

from flask import Flask, request, jsonify
import requests
import logging
import os

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# TODO: Ensure this URL matches the service name and port defined in docker-compose.yml
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:5001/compute")

@app.route("/calc", methods=["POST"])
def calc():
    """
    Forward JSON body to backend's /compute endpoint and return the backend response.
    Expected input JSON: {"a": <num>, "b": <num>}
    """
    try:
        payload = request.get_json(force=True)
        logging.info(f"Received /calc request: {payload}")

        # Basic sanity check (students can expand)
        if not isinstance(payload, dict) or "a" not in payload or "b" not in payload:
            return jsonify({"error": "Invalid input, expected JSON with keys 'a' and 'b'"}), 400

        # Forward request to backend (service name used in compose)
        resp = requests.post(BACKEND_URL, json=payload, timeout=5)

        # Forward status code and JSON response from backend
        return jsonify(resp.json()), resp.status_code

    except requests.exceptions.RequestException as re:
        logging.exception("Error contacting backend service")
        return jsonify({"error": "Failed to contact backend"}), 502
    except Exception as e:
        logging.exception("Unhandled error in frontend /calc")
        return jsonify({"error": "Internal server error"}), 500


@app.route("/")
def index():
    return "Frontend running. POST JSON to /calc with {\"a\": <num>, \"b\": <num>}"

if __name__ == "__main__":
    # For local debugging (outside Compose), the frontend can be run directly:
    app.run(host="0.0.0.0", port=8080)
