from flask import Flask, request, jsonify
from admin import Admin

app = Flask(__name__)

admin = Admin()

@app.route("/login", methods=["POST"])
def login():

    email = request.json.get("email")
    password = request.json.get("password")

    user = admin.login(
        email,
        password
    )

    if user:

        return jsonify({
            "status": True,
            "user": user
        })

    return jsonify({
        "status": False,
        "message": "Invalid Credentials"
    })