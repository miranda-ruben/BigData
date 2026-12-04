import requests

# Ollama runs on our computer at this address
URL = "http://localhost:11434/api/generate"


def classify(message):
    # cut long messages so the model is faster
    message = message[:1000]

    question = (
        "Is this message phishing or a scam? "
        "Answer with only one word: phishing or safe.\n\n"
        "Message: " + message
    )

    data = {
        "model": "phi3:mini",
        "prompt": question,
        "stream": False,
        "options": {"temperature": 0, "num_predict": 10},  # max 10 words of answer
    }

    try:
        response = requests.post(URL, json=data, timeout=120)
        answer = response.json()["response"].lower()
    except Exception:
        return "error"

    if "phishing" in answer:
        return "phishing"
    return "safe"


# quick test when we run this file directly
if __name__ == "__main__":
    print(classify("URGENT: your bank account is locked. Click http://bank-verify.xyz to confirm your password."))