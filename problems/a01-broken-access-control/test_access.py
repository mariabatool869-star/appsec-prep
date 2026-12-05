import secure_app

ALICE = {"Authorization": "Bearer token-alice"}
client = secure_app.app.test_client()

def test_alice_can_open_her_document():
    assert client.get("/documents/1", headers=ALICE).status_code == 200

def test_alice_cannot_open_bobs_document():
    assert client.get("/documents/2", headers=ALICE).status_code == 404

def test_login_is_required():
    assert client.get("/documents/1").status_code == 401