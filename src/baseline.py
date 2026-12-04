import os
import time
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 1. load the data we prepared
train = pd.read_csv("data/processed/train.csv")
test = pd.read_csv("data/processed/test.csv")

# 2. turn the text into numbers (TF-IDF = how important each word is)
vectorizer = TfidfVectorizer(max_features=50000, ngram_range=(1, 2), stop_words="english")
X_train = vectorizer.fit_transform(train["text"])
X_test = vectorizer.transform(test["text"])

# 3. train a simple model
start = time.time()
model = LogisticRegression(max_iter=1000)
model.fit(X_train, train["label"])
train_time = time.time() - start

# 4. predict on the test set
start = time.time()
predictions = model.predict(X_test)
predict_time = time.time() - start

# 5. measure how good it is
accuracy = accuracy_score(test["label"], predictions)
precision = precision_score(test["label"], predictions)
recall = recall_score(test["label"], predictions)
f1 = f1_score(test["label"], predictions)

results = (
    "BASELINE: TF-IDF + Logistic Regression\n"
    f"Accuracy:  {accuracy:.4f}\n"
    f"Precision: {precision:.4f}\n"
    f"Recall:    {recall:.4f}\n"
    f"F1 score:  {f1:.4f}\n"
    f"Training time (s):   {train_time:.2f}\n"
    f"Prediction time (s): {predict_time:.2f} for {len(test)} messages\n"
)
print(results)

# 6. save the results (to commit) and the model (not committed)
os.makedirs("results", exist_ok=True)
with open("results/baseline_results.txt", "w") as f:
    f.write(results)

os.makedirs("models", exist_ok=True)
joblib.dump(vectorizer, "models/vectorizer.joblib")
joblib.dump(model, "models/baseline_model.joblib")
print("Saved results and model.")