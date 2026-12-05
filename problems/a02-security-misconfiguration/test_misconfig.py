import os
from pathlib import Path

# Fake secrets, set BEFORE importing the app (it refuses to start without them)
os.environ.update({
    "DB_PASSWORD": "test-db-pass",
    "API_KEY": "test-api-key",
    "ADMIN_USER": "test-admin",
    "ADMIN_PASS": "Test-Pass-123",
})

import secure_app

client = secure_app.app.test_client()


def test_default_admin_login_is_refused():
    r = client.post("/admin/login", json={"user": "admin", "password": "admin"})
    assert r.status_code == 401


def test_real_admin_can_still_log_in():
    r = client.post("/admin/login",
                    json={"user": "test-admin", "password": "Test-Pass-123"})
    assert r.status_code == 200


def test_errors_do_not_leak_internals():
    r = client.get("/crash")
    body = r.get_data(as_text=True)
    assert r.status_code == 500
    assert "Traceback" not in body
    assert "secure_app.py" not in body
    assert "ZeroDivisionError" not in body


def test_normal_404_is_still_404():
    assert client.get("/does-not-exist").status_code == 404


def test_no_secrets_written_in_the_code():
    source = (Path(__file__).parent / "secure_app.py").read_text()
    assert "FAKE" not in source
    assert "sk_live" not in source