import os
import secrets

from flask import Flask, request, jsonify
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

# FIX 1: secrets come from the environment, never from the code
DB_PASSWORD = os.environ.get("DB_PASSWORD")
API_KEY = os.environ.get("API_KEY")
ADMIN_USER = os.environ.get("ADMIN_USER")
ADMIN_PASS = os.environ.get("ADMIN_PASS")

# Stop loudly if a secret is missing, rather than running unsafely
for name, value in [("DB_PASSWORD", DB_PASSWORD), ("API_KEY", API_KEY),
                    ("ADMIN_USER", ADMIN_USER), ("ADMIN_PASS", ADMIN_PASS)]:
    if not value:
        raise RuntimeError(f"Missing required setting: {name}")


@app.post("/admin/login")
def admin_login():
    data = request.get_json(silent=True) or {}
    user_ok = secrets.compare_digest(str(data.get("user", "")), ADMIN_USER)
    pass_ok = secrets.compare_digest(str(data.get("password", "")), ADMIN_PASS)
    # FIX 2: no default credentials; they are set outside the code
    if user_ok and pass_ok:
        return jsonify({"status": "welcome admin"})
    return jsonify({"status": "denied"}), 401


@app.get("/crash")
def crash():
    return 1 / 0  # simulates a bug


# FIX 3: details go to the server log, the user gets a generic message
@app.errorhandler(Exception)
def handle_error(e):
    if isinstance(e, HTTPException):
        return jsonify({"error": e.name}), e.code
    app.logger.exception("Unhandled error")
    return jsonify({"error": "Internal server error"}), 500