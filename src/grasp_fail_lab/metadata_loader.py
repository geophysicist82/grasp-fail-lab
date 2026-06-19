
from pathlib import Path
import json

DATA_ROOT = Path("data/raw/guardian/ur5fail_train")

def load_jsonl(path: Path):
    items = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                items.append(json.loads(line))
    return items

def load_all_metadata(root: Path | None = None):
    if root is None:
        root = DATA_ROOT

    metadata = {}

    for jsonl_file in root.glob("*.jsonl"):
        key = jsonl_file.stem  # e.g. "metadata_execution"
        metadata[key] = load_jsonl(jsonl_file)

    return metadata

def build_metadata_index(metadata_list):
    """
    Build a dictionary mapping episode_id → metadata dict.
    """
    index = {}
    for item in metadata_list:
        episode_id = item.get("episode_id")
        if episode_id is not None:
            index[episode_id] = item
    return index


def attach_metadata_to_episodes(episodes, metadata_index):
    """
    Attach metadata to each Episode object based on episode_id.
    """
    for ep in episodes:
        ep.metadata = metadata_index.get(ep.episode_id, None)
    return episodes
