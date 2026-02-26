import os
import random

TARGET_COUNT = 200
CLASS_PATH = "dataset/pests/train/rice_hispa"

def reduce_class_size():
    images = os.listdir(CLASS_PATH)

    print(f"Original count: {len(images)}")

    if len(images) <= TARGET_COUNT:
        print("No need to reduce.")
        return

    random.shuffle(images)
    images_to_delete = images[TARGET_COUNT:]

    for img in images_to_delete:
        os.remove(os.path.join(CLASS_PATH, img))

    print(f"New count: {len(os.listdir(CLASS_PATH))}")

if __name__ == "__main__":
    reduce_class_size()
