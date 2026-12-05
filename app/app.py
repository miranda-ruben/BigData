import os
import sys
from flask import Flask, request, jsonify, render_template

# so Python can find our classifier in the src folder
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from llm_classifier import classify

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

    # ask the LLM
    result = classify(message)

    if result == "phishing":
        answer = "WARNING: this message looks like PHISHING. Do not click any links or share personal information."
    elif result == "safe":
        answer = "This message looks SAFE."
    else:
        answer = "Could not reach the AI model. Make sure Ollama is running."

    answer += "\n\n(This is an AI estimate, not a guarantee.)"
    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True, port=5000)