import time
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from llm_classifier import classify

N = 50  # how many messages to test

# take 50 random messages from the test set
test = pd.read_csv("data/processed/test.csv")
sample = test.sample(n=N, random_state=42)

# ---- the LLM ----
llm_answers = []
errors = 0
start = time.time()
for text in sample["text"]:
    answer = classify(text)
    if answer == "phishing":
        llm_answers.append(1)
    else:
        llm_answers.append(0)   # "safe" and "error" both count as 0
    if answer == "error":
        errors += 1
    print(len(llm_answers), "/", N, answer)
llm_time = time.time() - start

# ---- the baseline, on the same messages ----
vectorizer = joblib.load("models/vectorizer.joblib")
baseline = joblib.load("models/baseline_model.joblib")
start = time.time()
baseline_answers = baseline.predict(vectorizer.transform(sample["text"]))
baseline_time = time.time() - start

# ---- compare ----
real = sample["label"]
text = "Messages tested: " + str(N) + "   LLM errors: " + str(errors) + "\n\n"
text += "LLM:\n"
text += f"  Accuracy {accuracy_score(real, llm_answers):.3f}\n"
text += f"  Precision {precision_score(real, llm_answers, zero_division=0):.3f}\n"
text += f"  Recall {recall_score(real, llm_answers, zero_division=0):.3f}\n"
text += f"  F1 {f1_score(real, llm_answers, zero_division=0):.3f}\n"
text += f"  Time {llm_time:.1f} seconds\n\n"
text += "BASELINE:\n"
text += f"  Accuracy {accuracy_score(real, baseline_answers):.3f}\n"
text += f"  Precision {precision_score(real, baseline_answers, zero_division=0):.3f}\n"
text += f"  Recall {recall_score(real, baseline_answers, zero_division=0):.3f}\n"
text += f"  F1 {f1_score(real, baseline_answers, zero_division=0):.3f}\n"
text += f"  Time {baseline_time:.1f} seconds\n"

print(text)

with open("results/llm_results.txt", "w") as file:
    file.write(text)