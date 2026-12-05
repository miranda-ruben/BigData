
import pandas as pd
import importlib
import importlib.util
import time
import math
from statistics import median

try:
    dd = importlib.import_module("dask.dataframe")
except ImportError:
    dd = None

# Load original dataset
try:
    df = pd.read_json("data/raw/texts.json")
except ValueError:
    df = pd.read_json("data/raw/texts.json", lines=True)

df = df[["text", "label"]]
df = df.dropna()
df["text"] = df["text"].astype(str)
df["label"] = df["label"].astype(int)


# Pandas processing
def process_pandas(data):
    data = data.copy()

    data["text"] = data["text"].str.strip()
    data = data[data["text"] != ""]
    data["length"] = data["text"].str.len()

    return data.groupby("label")["length"].sum().to_dict()


# Polars processing
def process_polars(data):
    pl = importlib.import_module("polars")
    data = pl.from_pandas(data)

    data = data.with_columns(
        pl.col("text").str.strip_chars()
    )

    data = data.filter(pl.col("text") != "")

    data = data.with_columns(
        pl.col("text").str.len_chars().alias("length")
    )

    result = data.group_by("label").agg(
        pl.col("length").sum()
    )

    return dict(result.iter_rows())


# Dask processing
def process_dask(data):
    data = dd.from_pandas(data, npartitions=4)

    data["text"] = data["text"].str.strip()
    data = data[data["text"] != ""]
    data["length"] = data["text"].str.len()

    result = data.groupby("label")["length"].sum().compute()

    return result.to_dict()


# Dataset sizes
sizes = [
    1000,
    10000,
    20000,
    50000,
    100000,
    200000,
    500000
]

results = []

methods = {
    "Pandas": process_pandas,
}

if dd is not None:
    methods["Dask"] = process_dask

if importlib.util.find_spec("polars") is not None:
    methods["Polars"] = process_polars


# Run benchmarks
for size in sizes:

    repetitions = math.ceil(size / len(df))

    data = pd.concat(
        [df] * repetitions,
        ignore_index=True
    ).head(size)

    print(f"\nDataset size: {size}")

    expected = process_pandas(data)

    for name, function in methods.items():

        times = []

        for _ in range(3):

            start = time.perf_counter()

            output = function(data)

            elapsed = time.perf_counter() - start

            assert output == expected

            times.append(elapsed)

        duration = median(times)
        throughput = size / duration

        print(f"{name}: {duration:.4f} seconds")

        results.append({
            "Dataset Size": size,
            "Method": name,
            "Time": duration,
            "Messages per Second": throughput
        })


# Save benchmark results
results_df = pd.DataFrame(results)

results_df.to_csv(
    "results/scalability_results.csv",
    index=False
)

print("\nBenchmark completed.")
print(results_df)
