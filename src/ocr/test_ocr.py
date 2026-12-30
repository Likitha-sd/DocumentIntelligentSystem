from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text

dataset = load_sroie_dataset()

sample = dataset["test"][0]
image = sample["image"]

text = extract_text(image)

print("\n--- EXTRACTED OCR TEXT ---\n")
print(text)

print("\n--- GROUND TRUTH ---\n")
print(sample["entities"])