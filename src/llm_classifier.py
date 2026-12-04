import requests

# Ollama runs on our computer at this address
URL = "http://localhost:11434/api/generate"


def classify(message):
    # cut long messages so the model is faster
    message = message[:1500]

    question = (
        "Is this message phishing or a scam? "
        "Answer with only one word: phishing or safe.\n\n"
        "Message: " + message
    )

    data = {"model": "phi3:mini", "prompt": question, "stream": False}
    response = requests.post(URL, json=data, timeout=300)
    answer = response.json()["response"].lower()

    if "phishing" in answer:
        return "phishing"
    return "safe"


# quick test when we run this file directly
if __name__ == "__main__":
    print(classify("URGENT: your bank account is locked. Click http://bank-verify.xyz to confirm your password."))