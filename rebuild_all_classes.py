import os
import shutil

BASE_DIR = "dataset"
ALL_CLASSES_DIR = os.path.join(BASE_DIR, "all_classes")

# Clear the directory first for a true "rebuild"
if os.path.exists(ALL_CLASSES_DIR):
    print(f"Clearing existing {ALL_CLASSES_DIR}...")
    shutil.rmtree(ALL_CLASSES_DIR)

os.makedirs(ALL_CLASSES_DIR, exist_ok=True)

main_folders = ["deficiencies", "diseases", "pests"]

print("Starting rebuild process...")

for main in main_folders:
    main_path = os.path.join(BASE_DIR, main)
    print(f"Processing folder: {main}")

    for split in ["train", "val", "test"]:
        split_path = os.path.join(main_path, split)

        if not os.path.exists(split_path):
            continue

        for class_name in os.listdir(split_path):
            class_path = os.path.join(split_path, class_name)

            if not os.path.isdir(class_path):
                continue

            # Remove "rice_" prefix if exists
            clean_name = class_name.replace("rice_", "")

            dest_class_path = os.path.join(ALL_CLASSES_DIR, clean_name)
            os.makedirs(dest_class_path, exist_ok=True)

            for img in os.listdir(class_path):
                src = os.path.join(class_path, img)
                dst = os.path.join(dest_class_path, img)

                shutil.copy(src, dst)

print("\n✅ All classes rebuilt correctly.")
