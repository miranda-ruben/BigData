from huggingface_hub import hf_hub_download
import shutil

# download the file from Hugging Face
file = hf_hub_download(
    repo_id="ealvaradob/phishing-dataset",
    filename="texts.json",
    repo_type="dataset",
)

# copy it into our data/raw folder
shutil.copy(file, "data/raw/texts.json")
print("Done, saved in data/raw/texts.json")