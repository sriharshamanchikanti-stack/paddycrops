import os
import shutil

BASE_DIR = "dataset"
ALL_CLASSES_DIR = os.path.join(BASE_DIR, "all_classes")

# Create all_classes folder
os.makedirs(ALL_CLASSES_DIR, exist_ok=True)

main_folders = ["deficiencies", "diseases", "pests"]

print("Starting merge process...")

for main in main_folders:
    main_path = os.path.join(BASE_DIR, main)
    print(f"Processing folder: {main}")

    for split in ["train", "val", "test"]:
        split_path = os.path.join(main_path, split)

        if not os.path.exists(split_path):
            print(f"  Split not found: {split}")
            continue

        print(f"  Processing split: {split}")
        for class_name in os.listdir(split_path):
            class_path = os.path.join(split_path, class_name)

            if not os.path.isdir(class_path):
                continue

            dest_class_path = os.path.join(ALL_CLASSES_DIR, class_name)
            os.makedirs(dest_class_path, exist_ok=True)

            images = os.listdir(class_path)
            # print(f"    Merging {len(images)} images for class: {class_name}")
            
            for img in images:
                src = os.path.join(class_path, img)
                dst = os.path.join(dest_class_path, img)

                if not os.path.exists(dst):
                    shutil.copy2(src, dst)

print("\n✅ All classes merged successfully into dataset/all_classes/")
