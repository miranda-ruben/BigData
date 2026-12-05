
import pandas as pd
import dask.dataframe as dd
import time
import math
from statistics import median

# Load dataset
try:
    df = pd.read_json("data/raw/texts.json")
except ValueError:
    df = pd.read_json("data/raw/texts.json", lines=True)

df = df[["text", "label"]].dropna()
df["text"] = df["text"].astype(str)
df["label"] = df["label"].astype(int)

# Create larger dataset
size = 100000

data = pd.concat(
    [df] * math.ceil(size / len(df)),
    ignore_index=True
).head(size)

# Keep partitions constant for a fair comparison
workers = [1, 2, 4, 8]

results = []

for worker_count in workers:

    times = []

    for _ in range(3):

        start = time.perf_counter()

        ddf = dd.from_pandas(data, npartitions=16)

        ddf["text"] = ddf["text"].str.strip()
        ddf = ddf[ddf["text"] != ""]
        ddf["length"] = ddf["text"].str.len()

        result = ddf.groupby("label")["length"].sum().compute(
            scheduler="threads",
            num_workers=worker_count
        )

        elapsed = time.perf_counter() - start
        times.append(elapsed)

    duration = median(times)

    print(f"{worker_count} workers: {duration:.4f} seconds")

    results.append({
        "Workers": worker_count,
        "Dataset Size": size,
        "Time": duration,
        "Messages per Second": size / duration
    })

results_df = pd.DataFrame(results)

results_df["Speedup"] = (
    results_df["Time"].iloc[0] / results_df["Time"]
)

results_df.to_csv(
    "results/parallel_scalability_results.csv",
    index=False
)

print("\nParallel benchmark completed.")
print(results_df)
