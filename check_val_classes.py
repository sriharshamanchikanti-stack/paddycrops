import os

VAL_DIR = "dataset/stage1/val"
if not os.path.exists(VAL_DIR):
    print(f"Error: {VAL_DIR} not found")
else:
    subdirs = [d for d in os.listdir(VAL_DIR) if os.path.isdir(os.path.join(VAL_DIR, d))]
    print(f"Validation Subdirectories: {subdirs}")
    for subdir in subdirs:
        subdir_path = os.path.join(VAL_DIR, subdir)
        files = [f for f in os.listdir(subdir_path) if os.path.isfile(os.path.join(subdir_path, f))]
        print(f"Class '{subdir}': {len(files)} files")
