import pandas as pd
from sklearn.model_selection import train_test_split

# 1. load the data
try:
    df = pd.read_json("data/raw/texts.json")
except ValueError:
    df = pd.read_json("data/raw/texts.json", lines=True)

print("Columns:", list(df.columns))
print("Rows at the start:", len(df))

# 2. clean the data
df = df[["text", "label"]]            # keep only the 2 columns we need
df = df.dropna()                      # remove empty rows
df = df.drop_duplicates(subset="text")  # remove duplicate texts
df["text"] = df["text"].str.strip()   # remove extra spaces
df = df[df["text"] != ""]             # remove empty texts

print("Rows after cleaning:", len(df))
print("Label counts (0 = safe, 1 = phishing):")
print(df["label"].value_counts())

# 3. split into train (80%) and test (20%)
train, test = train_test_split(df, test_size=0.2, random_state=42)

# 4. save
train.to_csv("data/processed/train.csv", index=False)
test.to_csv("data/processed/test.csv", index=False)
print("Saved train:", len(train), "and test:", len(test))