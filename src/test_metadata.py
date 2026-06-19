from grasp_fail_lab.metadata_loader import load_all_metadata

meta = load_all_metadata()

print(meta.keys())


meta['metadata_execution'][0]


from grasp_fail_lab.metadata_loader import load_all_metadata
from grasp_fail_lab.data_loader import load_all_episodes
from grasp_fail_lab.joiner import build_metadata_index, attach_metadata_to_episodes

meta = load_all_metadata()
episodes = load_all_episodes()

metadata_index = build_metadata_index(meta["metadata_execution"])
episodes = attach_metadata_to_episodes(episodes, metadata_index)

print(episodes[0].metadata)




from grasp_fail_lab.dataframe_builder import episodes_to_dataframe

df = episodes_to_dataframe(episodes)
print(df.head())
print(df.columns)
print(len(df))
