# BigData

Project for the Big Data course. We built a phishing/scam message detector and compared two ways of doing it: a simple TF-IDF + logistic regression model, and a small LLM running locally with Ollama. There's also a small Flask app where you paste a message and get an answer, and some scripts that test how Pandas, Polars and Dask scale.

The data comes from the Hugging Face dataset `ealvaradob/phishing-dataset` (label 0 = safe, 1 = phishing).

## Folders

- `app/` the Flask app (`app.py`, plus the HTML, JS and CSS)
- `src/` all the scripts (see below)
- `data/raw/` and `data/processed/` the dataset, not committed
- `models/` saved baseline model, not committed
- `results/` result files we did commit
- `notebooks/` empty for now

## Setup

You need Python 3 and Ollama (https://ollama.com). Ollama is only needed for the LLM parts and the web app.

```
git clone https://github.com/miranda-ruben/BigData.git
cd BigData
python -m venv .venv
.venv\Scripts\activate        # on Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

For the LLM:

```
ollama pull phi3:mini
```

and make sure Ollama is running.

## Running things

Always run from the main `BigData` folder, otherwise the file paths break. Go in this order:

```
python src/download_data.py          # gets data/raw/texts.json
python src/prepare_data.py           # cleans it, makes train.csv and test.csv
python src/baseline.py               # trains the baseline, saves results + model
python src/evaluate_llm.py           # LLM vs baseline on 50 messages
python src/scalability.py            # pandas vs polars vs dask
python src/parallel_scalability.py   # dask with 1, 2, 4, 8 workers
python app/app.py                    # web app on http://localhost:5000
```

`evaluate_llm.py` needs Ollama running and needs the baseline to be trained first. It takes a long time (around 8 minutes for 50 messages on our laptops).

## What each script does

- `prepare_data.py` removes empty rows, duplicates and empty texts, then splits 80/20.
- `baseline.py` TF-IDF (50k features, unigrams and bigrams) with logistic regression.
- `llm_classifier.py` sends the message to Ollama with a prompt and four examples and returns `phishing`, `safe` or `error` (if Ollama can't be reached). Messages are cut at 1000 characters.
- `evaluate_llm.py` runs the LLM and the baseline on the same 50 random test messages and writes `results/llm_results.txt`.
- `scalability.py` repeats the dataset up to different sizes (1k to 500k) and times the same job in Pandas, Polars and Dask. Median of 3 runs.
- `parallel_scalability.py` same idea with Dask on 100k rows and a different number of workers.

## Results

Baseline on the full test set (4028 messages): accuracy 0.963, precision 0.966, recall 0.936, F1 0.951. Training takes under a second.

LLM on 50 messages (the baseline got 0.96 accuracy on the same 50):

- phi3:mini, basic prompt: accuracy 0.64, F1 0.68, 507 s
- phi3:mini, prompt with examples: accuracy 0.72, F1 0.75, 508 s
- Qwen, prompt with examples: accuracy 0.72, F1 0.75, 407 s

So the baseline is a lot better and a lot faster. The LLM flags too many normal messages as phishing (recall is high but precision is low).

`evaluate_llm.py` overwrites `results/llm_results.txt` every time, so the `v1`, `v2` and `qwen` files in `results/` were renamed by hand after each run. Do the same if you run it again and want to keep the old one.

## If something breaks

- `FileNotFoundError` for a data file: you're not in the main folder, or you skipped download/prepare.
- The app says it can't reach the AI model: Ollama isn't running, or the model isn't pulled (`ollama list` to check).
- To change the model or Ollama address, edit `MODEL` and `URL` at the top of `src/llm_classifier.py`.

The app's answer is just an AI guess, so don't treat it as proof that a message is safe.