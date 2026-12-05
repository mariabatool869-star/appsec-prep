from flask import Flask, request, jsonify, abort

app = Flask(__name__)

USERS = {"token-alice": "alice", "token-bob": "bob"}

DOCUMENTS = {
    1: {"owner": "alice", "title": "Alice mortgage statement"},
    2: {"owner": "bob", "title": "Bob bank statement"},
}

def current_user():
    auth = request.headers.get("Authorization", "")
    return USERS.get(auth.removeprefix("Bearer "))

@app.get("/documents/<int:doc_id>")
def get_document(doc_id):
    user = current_user()
    if user is None:
        abort(401)
    doc = DOCUMENTS.get(doc_id)
    if doc is None or doc["owner"] != user:
        abort(404)   # same answer for "missing" and "not yours"
    return jsonify(doc)