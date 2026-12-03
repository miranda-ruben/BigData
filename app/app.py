
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder=None)


@app.route("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.route("/style.css")
def css():
    return send_from_directory(app.root_path, "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(app.root_path, "script.js")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"answer": "Please enter a message."}), 400

    return jsonify({
        "answer": "Message received successfully:\n" + message
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
