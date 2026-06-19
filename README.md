# 🧪 grasp‑fail‑lab
Robotic Manipulation Failure Analysis & Applied‑AI Modeling

Robotic grasping is brittle. Even state‑of‑the‑art systems fail due to sensor noise, occlusion, slippage, misalignment, and unpredictable real‑world dynamics. **grasp‑fail‑lab** is a research‑grade applied‑AI project focused on understanding, modeling, and predicting these failure modes using the Guardian / DARPA‑style multimodal manipulation dataset.

This repository includes tools for loading episodes, joining metadata, building structured dataframes, and interactively exploring failures through a custom episode viewer.

---

# 🚀 Project Goals
- Build a failure‑mode taxonomy for robotic grasp attempts  
- Perform exploratory analysis on multimodal logs (images, metadata, trajectories)  
- Develop a clean, reproducible applied‑AI workflow for robotics  
- Train baseline and advanced models for failure prediction  
- Produce research‑style visualizations and insights  
- Create a foundation for future extensions (simulation, augmentation, sensor fusion)

---

# 📦 Dataset: Guardian Robotic Manipulation Failures
This project uses a real‑world robotic manipulation dataset containing:

- Episode‑level metadata  
- Subtask annotations  
- Success/failure labels  
- Object descriptors  
- RGB images from multiple viewpoints  
- Robot state information (planned for future integration)

A helper script (`download_guardian.py`) is included to download and organize the dataset into the expected folder structure.

---

# 🧰 Repository Structure
```
grasp-fail-lab/
│
├── data/
│   ├── raw/
│   │   └── guardian/
│   │       └── ur5fail_train/      # Raw dataset (ignored by Git)
│   ├── processed/                  # (empty for now)
│   └── external/                   # (empty for now)
│
├── notebooks/
│   └── 01_episode_viewer.ipynb     # The only notebook so far
│
├── src/
│   └── grasp_fail_lab/
│       ├── __init__.py
│       ├── data_loader.py
│       ├── metadata_loader.py
│       ├── joiner.py
│       ├── dataframe_builder.py
│       └── download_guardian.py
│
├── .gitignore
├── README.md
└── requirements.txt

```

# 🎛 Episode Viewer (Interactive Tool)
This repository includes a custom Jupyter‑based episode viewer that supports:

Filtering by task and failure mode

Next/Previous navigation

Metadata inspection (task, subtask, reward, objects, instructions)

Image visualization for each episode

Clean UI for dataset exploration

This tool is the foundation for downstream analysis, debugging, and modeling.

# 🧭 Current Status
Dataset downloaded and organized

Episode loader implemented

Metadata loader implemented

Metadata index + join pipeline complete

DataFrame builder implemented

Interactive episode viewer built

Ready for modeling + dashboard phase

# 🔮 Roadmap
[ ] Build full dashboard (charts, timelines, thumbnails)

[ ] Create failure‑mode taxonomy

[ ] Train baseline classifier

[ ] Add anomaly detection module

[ ] Explore multimodal fusion models

[ ] Write research‑style report