def build_metadata_index(metadata):
    index = {}

    for entry in metadata:
        taskvar = entry["taskvar"]                     # e.g. "real_put_fruit_in_box+0"
        episode_id = str(entry["episode_id"])          # convert int → str
        failure_mode = entry["failure_mode"]

        # split taskvar into task + variant
        if "+" in taskvar:
            task, variant = taskvar.split("+", 1)
            variant = "+" + variant
        else:
            task = taskvar
            variant = ""

        key = (task, variant, episode_id, failure_mode)
        index[key] = entry

    return index


def attach_metadata_to_episodes(episodes, metadata_index):
    for ep in episodes:
        # convert "ep_0" → "0"
        ep_id_clean = ep.episode_id.replace("ep_", "")

        key = (ep.task, ep.variant, ep_id_clean, ep.failure_category)

        if key in metadata_index:
            ep.metadata = metadata_index[key]
        else:
            ep.metadata = None

    return episodes
