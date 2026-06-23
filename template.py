import os

folders = [
    "data",
    "models",
    "outputs",
    "src"
]

files = [
    "main.py",
    "requirements.txt",
    "README.md",
    "src/__init__.py",
    "src/data_loader.py",
    "src/preprocessing.py",
    "src/visualizer.py",
    "src/train_model.py",
    "src/train_ann.py",
    "src/predict.py"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    if not os.path.exists(file):
        with open(file, "w"):
            pass

print("Project structure created successfully!")