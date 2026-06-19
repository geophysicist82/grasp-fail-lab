from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="paulpacaud/ur5fail_train_dataset",
    repo_type="dataset",
    local_dir="data/raw/guardian/ur5fail_train",
    local_dir_use_symlinks=False
)

print("Download complete.")
