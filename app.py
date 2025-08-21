from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def index():
    return "Bot online!"

@app.route('/ping', methods=['GET'])
def ping():
    return "Bot activo", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
