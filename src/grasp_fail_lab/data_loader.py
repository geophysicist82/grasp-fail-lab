from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Optional
import json

DATA_ROOT = Path("data/raw/guardian/ur5fail_train")


@dataclass
class Timestep:
    t: int
    images: List[Path]


@dataclass
class Episode:
    task: str                 # e.g. "real_stack_cup"
    variant: str              # e.g. "+0"
    failure_category: str     # e.g. "no_grasp", "ground_truth"
    episode_id: str           # e.g. "ep_2"
    timesteps: List[Timestep] = field(default_factory=list)
    label: Optional[str] = None
    metadata: Dict = field(default_factory=dict)


def _parse_task_name(task_folder: Path):
    # "real_stack_cup+0" -> ("real_stack_cup", "+0")
    name = task_folder.name
    if "+" in name:
        base, variant = name.split("+", 1)
        return base, f"+{variant}"
    return name, ""


def load_all_episodes(records_root: Path | None = None) -> List[Episode]:
    if records_root is None:
        records_root = DATA_ROOT / "records"

    episodes: List[Episode] = []

    for task_folder in sorted(records_root.iterdir()):
        if not task_folder.is_dir():
            continue

        task_name, variant = _parse_task_name(task_folder)

        # failure categories: ground_truth, no_grasp, wrong_object, ...
        for failure_cat in sorted(task_folder.iterdir()):
            if not failure_cat.is_dir():
                continue

            for ep_dir in sorted(failure_cat.iterdir()):
                if not ep_dir.is_dir() or not ep_dir.name.startswith("ep_"):
                    continue

                ep = Episode(
                    task=task_name,
                    variant=variant,
                    failure_category=failure_cat.name,
                    episode_id=ep_dir.name,
                )

                # timesteps: 0, 1, ...
                for ts_dir in sorted(ep_dir.iterdir()):
                    if not ts_dir.is_dir():
                        continue
                    try:
                        t = int(ts_dir.name)
                    except ValueError:
                        continue

                    # all PNGs in this timestep
                    imgs = sorted(ts_dir.glob("*.png"))
                    if not imgs:
                        continue

                    ep.timesteps.append(Timestep(t=t, images=imgs))

                if ep.timesteps:
                    episodes.append(ep)

    return episodes
