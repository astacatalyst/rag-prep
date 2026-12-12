from pathlib import Path

data_folder = Path(__file__).resolve().parent.parent / "data"

files = list(data_folder.glob("*.txt"))

print("Folder exists:", data_folder.exists())
print("Files found:", files)

for file in files:
    print(file.name)