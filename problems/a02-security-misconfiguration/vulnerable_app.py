import traceback
from flask import Flask, request, jsonify

app = Flask(__name__)

# MISCONFIGURATION 1: secrets written directly in the code
DB_PASSWORD = "FAKE-prod-db-password-123"
API_KEY = "sk_live_FAKE1234567890"

# MISCONFIGURATION 2: default admin credentials
ADMIN_USER = "admin"
ADMIN_PASS = "admin"


@app.post("/admin/login")
def admin_login():
    data = request.get_json(force=True)
    if data.get("user") == ADMIN_USER and data.get("password") == ADMIN_PASS:
        return jsonify({"status": "welcome admin"})
    return jsonify({"status": "denied"}), 401


@app.get("/crash")
def crash():
    return 1 / 0  # simulates a bug


# MISCONFIGURATION 3: detailed errors shown to the user
@app.errorhandler(Exception)
def handle_error(e):
    return jsonify({"error": str(e), "trace": traceback.format_exc()}), 500