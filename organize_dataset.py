import os
import shutil
import random

RAW_DIR = "dataset/raw"
OUTPUT_DIR = "dataset"

SPLIT_RATIO = (0.7, 0.15, 0.15)

# Keyword -> category mapping (checked against lowercased folder name)
CATEGORY_MAP = {
    # PESTS
    "hopper": "pests",
    "bug": "pests",
    "midge": "pests",
    "borer": "pests",
    "beetle": "pests",
    "worm": "pests",
    "maggot": "pests",
    "hispa": "pests",
    "mealybug": "pests",
    "thrips": "pests",
    "skipper": "pests",
    "folder": "pests",       # rice leaf folder
    "caterpillar": "pests",  # swarming caterpillar
    "caseworm": "pests",

    # DISEASES
    "blast": "diseases",
    "blight": "diseases",
    "smut": "diseases",
    "rot": "diseases",
    "spot": "diseases",
    "scald": "diseases",     # leaf scald
    "tungro": "diseases",
    "nematode": "diseases",
    "ufra": "diseases",
    "bakanae": "diseases",
    "brown": "diseases",     # narrow brown spot etc.

    # DEFICIENCIES
    "deficiency": "deficiencies",
    "nitrogen": "deficiencies",
    "phosphorus": "deficiencies",
    "potassium": "deficiencies",
    "zinc": "deficiencies",
    "magnesium": "deficiencies",
    "iron": "deficiencies",
    "boron": "deficiencies",
    "calcium": "deficiencies",
    "sulphur": "deficiencies",
}

# Classes to skip (ambiguous or don't fit any model)
SKIP_CLASSES = {"healthy", "healthy rice leaf"}

def clean_name(name):
    name = name.lower().strip()
    for token in [" rice", " leaf", " pest", " disease", " damage"]:
        name = name.replace(token, "")
    name = name.strip().replace(" ", "_")
    return name

def detect_category(folder_name):
    lower = folder_name.lower()
    for keyword, category in CATEGORY_MAP.items():
        if keyword in lower:
            return category
    return None  # unrecognized

def split_images(image_list):
    random.shuffle(image_list)
    n = len(image_list)
    train_end = int(SPLIT_RATIO[0] * n)
    val_end = train_end + int(SPLIT_RATIO[1] * n)
    return image_list[:train_end], image_list[train_end:val_end], image_list[val_end:]

def create_dirs(base_path, class_name):
    for split in ["train", "val", "test"]:
        os.makedirs(os.path.join(base_path, split, class_name), exist_ok=True)

def process_dataset():
    if not os.path.exists(RAW_DIR):
        print("ERROR: '{}' does not exist.".format(RAW_DIR))
        return

    folders = sorted([f for f in os.listdir(RAW_DIR) if os.path.isdir(os.path.join(RAW_DIR, f))])
    print("Found {} folders in raw.\n".format(len(folders)))

    skipped = []
    unrecognized = []

    for folder in folders:
        folder_path = os.path.join(RAW_DIR, folder)
        lower_folder = folder.lower().strip()

        if lower_folder in SKIP_CLASSES:
            print("SKIP: {}".format(folder))
            skipped.append(folder)
            continue

        clean_folder_name = clean_name(folder)
        category = detect_category(folder)

        if category is None:
            print("UNRECOGNIZED: '{}' -> skipping".format(folder))
            unrecognized.append(folder)
            continue

        images = [
            f for f in os.listdir(folder_path)
            if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.webp'))
        ]

        if not images:
            print("  No images in '{}', skipping.".format(folder))
            continue

        train, val, test = split_images(images)
        print("OK: '{}' -> '{}' [{}] | {} train / {} val / {} test".format(
            folder, clean_folder_name, category, len(train), len(val), len(test)))

        # --- Copy to sub-model folder (e.g., dataset/diseases/train/rice_blast) ---
        category_path = os.path.join(OUTPUT_DIR, category)
        create_dirs(category_path, clean_folder_name)

        for split_name, img_list in [("train", train), ("val", val), ("test", test)]:
            dst_dir = os.path.join(category_path, split_name, clean_folder_name)
            for img in img_list:
                shutil.copy2(os.path.join(folder_path, img), os.path.join(dst_dir, img))

        # --- Copy to stage1 folder (e.g., dataset/stage1/train/diseases) ---
        for split_name, img_list in [("train", train), ("val", val), ("test", test)]:
            s1_dir = os.path.join(OUTPUT_DIR, "stage1", split_name, category)
            os.makedirs(s1_dir, exist_ok=True)
            for img in img_list:
                new_name = "{}__{}".format(clean_folder_name, img)
                shutil.copy2(os.path.join(folder_path, img), os.path.join(s1_dir, new_name))

    print("\n=== Done ===")
    print("Skipped ({}): {}".format(len(skipped), skipped))
    print("Unrecognized ({}): {}".format(len(unrecognized), unrecognized))

if __name__ == "__main__":
    process_dataset()
