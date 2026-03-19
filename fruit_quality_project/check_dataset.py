import os

root = "dataset"

if not os.path.exists(root):
    print("❌ Dataset folder not found!")
else:
    for folder in os.listdir(root):
        path = os.path.join(root, folder)
        if os.path.isdir(path):
            images = os.listdir(path)
            print(folder, "-->", len(images), "images")
