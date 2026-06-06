from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "status": "success",
        "message": "Flask API Running"
    }

@app.route("/health")
def health():
    return {
        "status": "UP"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)