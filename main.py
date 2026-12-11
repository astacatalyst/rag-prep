from pathlib import Path
from src.chuncking import chunk_text

file_path = Path("data/sample.txt")

text = file_path.read_text(encoding="utf-8")

chunks = chunk_text(text)

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)