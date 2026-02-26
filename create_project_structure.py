
import os

project_root = "paddy_ai_project"

# Define the structure as dictionaries
dataset_structure = {
    "raw": {},  # Original untouched data
    "stage1": {
        "subdirs": ["train", "val", "test"]
    },
    "pests": {
        "subdirs": ["train", "val", "test"]
    },
    "diseases": {
        "subdirs": ["train", "val", "test"]
    },
    "deficiencies": {
        "subdirs": ["train", "val", "test"]
    }
}

models_structure = {
    "stage1": ["best_model.keras"],
    "pests": ["best_model.keras"],
    "diseases": ["best_model.keras"],
    "deficiencies": ["best_model.keras"]
}

training_structure = {
    "stage1": ["train.py"],
    "pests": ["train.py"],
    "diseases": ["train.py"],
    "deficiencies": ["train.py"],
    "common": ["model_builder.py", "data_loader.py", "callbacks.py", "utils.py"]
}

api_structure = ["app.py", "inference.py", "preprocessing.py"]

configs_structure = [
    "stage1_config.yaml",
    "pests_config.yaml",
    "diseases_config.yaml",
    "deficiencies_config.yaml"
]

root_files = ["requirements.txt", "README.md", ".gitignore"]


def create_structure():
    # 1. Create root directory
    if not os.path.exists(project_root):
        os.makedirs(project_root)
        print(f"Created root directory: {project_root}")
    
    # 2. Create dataset structure
    for category, content in dataset_structure.items():
        base_cat_path = os.path.join(project_root, "dataset", category)
        os.makedirs(base_cat_path, exist_ok=True)
        print(f"Created dataset folder: {base_cat_path}")
        
        subdirs = content.get("subdirs", [])
        for subdir in subdirs:
            subdir_path = os.path.join(base_cat_path, subdir)
            os.makedirs(subdir_path, exist_ok=True)
            print(f"Created subdir: {subdir_path}")

    # 3. Create models structure
    for model_type, files in models_structure.items():
        model_path = os.path.join(project_root, "models", model_type)
        os.makedirs(model_path, exist_ok=True)
        print(f"Created models folder: {model_path}")
        for f in files:
            file_path = os.path.join(model_path, f)
            if not os.path.exists(file_path):
                with open(file_path, "w") as fp:
                    pass  # Create empty file
                print(f"Created placeholder file: {file_path}")

    # 4. Create training structure
    for train_type, files in training_structure.items():
        train_path = os.path.join(project_root, "training", train_type)
        os.makedirs(train_path, exist_ok=True)
        print(f"Created training folder: {train_path}")
        for f in files:
            file_path = os.path.join(train_path, f)
            if not os.path.exists(file_path):
                with open(file_path, "w") as fp:
                    pass
                print(f"Created file: {file_path}")

    # 5. Create api structure
    api_path = os.path.join(project_root, "api")
    os.makedirs(api_path, exist_ok=True)
    for f in api_structure:
        file_path = os.path.join(api_path, f)
        if not os.path.exists(file_path):
            with open(file_path, "w") as fp:
                pass
            print(f"Created file: {file_path}")

    # 6. Create configs structure
    configs_path = os.path.join(project_root, "configs")
    os.makedirs(configs_path, exist_ok=True)
    for f in configs_structure:
        file_path = os.path.join(configs_path, f)
        if not os.path.exists(file_path):
            with open(file_path, "w") as fp:
                pass
            print(f"Created file: {file_path}")
            
    # 7. Create root files
    for f in root_files:
        file_path = os.path.join(project_root, f)
        if not os.path.exists(file_path):
            with open(file_path, "w") as fp:
                pass
            print(f"Created file: {file_path}")

if __name__ == "__main__":
    create_structure()
