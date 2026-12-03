from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"answer": "Please enter a message."}), 400

    # TODO: replace with real model prediction
    return jsonify({"answer": "Message received successfully:\n" + message})


if __name__ == "__main__":
    app.run(debug=True, port=5000)