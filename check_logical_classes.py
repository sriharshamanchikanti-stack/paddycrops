import os
from collections import Counter

TRAIN_DIR = "dataset/stage1/train"
if not os.path.exists(TRAIN_DIR):
    print(f"Error: {TRAIN_DIR} not found")
else:
    all_logical_classes = Counter()
    subdirs = [d for d in os.listdir(TRAIN_DIR) if os.path.isdir(os.path.join(TRAIN_DIR, d))]
    
    for subdir in subdirs:
        subdir_path = os.path.join(TRAIN_DIR, subdir)
        files = [f for f in os.listdir(subdir_path) if os.path.isfile(os.path.join(subdir_path, f))]
        for f in files:
            if "__" in f:
                prefix = f.split("__")[0]
            else:
                prefix = subdir + "_unknown"
            all_logical_classes[prefix] += 1
            
    sorted_classes = sorted(all_logical_classes.items(), key=lambda x: x[1])
    for cls, count in sorted_classes:
        print(f"{cls}: {count}")
    
    if sorted_classes:
        print(f"\nSmallest logical class is '{sorted_classes[0][0]}' with {sorted_classes[0][1]} files.")
    else:
        print("No files found.")
