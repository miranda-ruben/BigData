import shutil
from pathlib import Path

from huggingface_hub import hf_hub_download

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

cached = hf_hub_download(
    repo_id="ealvaradob/phishing-dataset",
    filename="texts.json",
    repo_type="dataset",
)
shutil.copy(cached, RAW_DIR / "texts.json")
print("Saved to", RAW_DIR / "texts.json")