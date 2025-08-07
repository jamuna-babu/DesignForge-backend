from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="mistralai/Mistral-7B-Instruct-v0.3",  # or v0.1 if you want
    local_dir="./mistral_model",
    local_dir_use_symlinks=False
)
