import pandas as pd

def episodes_to_dataframe(episodes):
    rows = []

    for ep in episodes:
        # clean episode_id: "ep_0" → "0"
        ep_id_clean = ep.episode_id.replace("ep_", "")

        # flatten all image paths across timesteps
        all_images = []
        for ts in ep.timesteps:
            for img in ts.images:
                all_images.append(str(img))

        # metadata fields (may be None)
        md = ep.metadata or {}

        row = {
            "task": ep.task,
            "variant": ep.variant,
            "episode_id": ep_id_clean,
            "failure_category": ep.failure_category,
            "num_timesteps": len(ep.timesteps),
            "image_paths": all_images,

            # metadata fields
            "metadata_taskvar": md.get("taskvar"),
            "task_instruction": md.get("task_instruction"),
            "visible_objects": md.get("visible_objects"),
            "plan": md.get("plan"),
            "reward": md.get("reward"),
            "planning_reward": md.get("planning_reward"),
            "execution_reward": md.get("execution_reward"),
            "metadata_failure_mode": md.get("failure_mode"),
        }

        rows.append(row)

    return pd.DataFrame(rows)





