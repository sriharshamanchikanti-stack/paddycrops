import os
import shutil
import random

DISEASE_DIR = "dataset/diseases"
CAP = 350

# Merge map: { "source_class": "target_class" }
# Source classes will be merged INTO target class, then deleted
MERGE_MAP = {
    # blast variants -> blast
    "leaf_blast": "blast",
    "rice_blast": "blast",

    # brown spot variants -> brown_spot
    "brownspot": "brown_spot",
    "rice_sheath_blight": "sheath_blight",   # rice_sheath_blight -> sheath_blight

    # bacterial blight variants -> bacterial_leaf_blight
    "bacterialblight": "bacterial_leaf_blight",
    "bacterial_blight": "bacterial_leaf_blight",

    # tungro variants -> tungro
    "rice_tungro": "tungro",

    # narrow brown spot -> brown_spot
    "narrow_brown_spot": "brown_spot",
}

def merge_and_cap():
    for split in ["train", "val", "test"]:
        split_path = os.path.join(DISEASE_DIR, split)
        if not os.path.exists(split_path):
            continue

        print(f"\n--- Processing {split} ---")

        # Step 1: Merge duplicates
        for src_class, tgt_class in MERGE_MAP.items():
            src_path = os.path.join(split_path, src_class)
            tgt_path = os.path.join(split_path, tgt_class)

            if not os.path.exists(src_path):
                continue

            os.makedirs(tgt_path, exist_ok=True)
            images = [f for f in os.listdir(src_path)
                      if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]

            moved = 0
            for img in images:
                src_file = os.path.join(src_path, img)
                # Prefix with source class to avoid filename collisions
                new_name = f"{src_class}__{img}"
                dst_file = os.path.join(tgt_path, new_name)
                shutil.move(src_file, dst_file)
                moved += 1

            shutil.rmtree(src_path)
            print(f"  Merged '{src_class}' -> '{tgt_class}' ({moved} images)")

        # Step 2: Cap classes above threshold
        classes = [d for d in os.listdir(split_path)
                   if os.path.isdir(os.path.join(split_path, d))]

        for cls in sorted(classes):
            cls_path = os.path.join(split_path, cls)
            images = [f for f in os.listdir(cls_path)
                      if os.path.splitext(f)[1].lower() in ('.jpg', '.jpeg', '.png', '.bmp')]

            if len(images) > CAP:
                random.shuffle(images)
                to_delete = images[CAP:]
                for img in to_delete:
                    os.remove(os.path.join(cls_path, img))
                print(f"  Capped '{cls}': {len(images)} -> {CAP}")
            else:
                print(f"  OK    '{cls}': {len(images)}")

    print("\n=== Final counts (train) ===")
    train_path = os.path.join(DISEASE_DIR, "train")
    for cls in sorted(os.listdir(train_path)):
        cls_path = os.path.join(train_path, cls)
        if os.path.isdir(cls_path):
            print(f"  {cls}: {len(os.listdir(cls_path))}")

if __name__ == "__main__":
    merge_and_cap()
