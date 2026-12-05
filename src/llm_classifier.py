import requests

# Ollama runs on our computer at this address
URL = "http://localhost:11434/api/generate"
MODEL = "phi3:mini"


def classify(message):
    # cut long messages so the model is faster
    message = message[:1000]

    question = (
        "You are a security expert. Decide if the message is phishing "
        "(a scam trying to steal money, passwords or personal information) "
        "or safe (a normal message).\n"
        "Most messages are normal, so only say phishing if you see clear warning signs "
        "like urgent threats, suspicious links, or requests for passwords or money.\n\n"
        "Example 1: 'Your account is locked, click http://secure-login.xyz and enter your password now' -> phishing\n"
        "Example 2: 'Hi, are we still meeting for lunch tomorrow at 12?' -> safe\n"
        "Example 3: 'Your package has arrived. Pay a 2 euro fee at http://dhl-pay.top' -> phishing\n"
        "Example 4: 'Attached is the report for Monday. Let me know if you have questions.' -> safe\n\n"
        "Answer with only one word: phishing or safe.\n\n"
        "Message: " + message
    )

    data = {
        "model": MODEL,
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