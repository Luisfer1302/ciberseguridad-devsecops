from flask import Flask, request
from markupsafe import escape
import subprocess
import os
import re

app = Flask(__name__)
API_SECRET_KEY = os.environ.get("API_SECRET_KEY")

@app.route("/")
def index():
    user = escape(request.args.get("user", "Invitado"))
    return f"<h1>Bienvenido {user}</h1>"

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    if not re.match(r"^[a-zA-Z0-9.-]+$", host):
        return "Host inválido", 400
    output = subprocess.check_output(["ping", "-c", "1", host], shell=False)
    return output

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
