import os

TRAIN_DIR = "dataset/stage1/train"
if not os.path.exists(TRAIN_DIR):
    print(f"Error: {TRAIN_DIR} not found")
else:
    subdirs = [d for d in os.listdir(TRAIN_DIR) if os.path.isdir(os.path.join(TRAIN_DIR, d))]
    print(f"Subdirectories: {subdirs}")
    for subdir in subdirs:
        subdir_path = os.path.join(TRAIN_DIR, subdir)
        files = [f for f in os.listdir(subdir_path) if os.path.isfile(os.path.join(subdir_path, f))]
        print(f"Class '{subdir}': {len(files)} files")
