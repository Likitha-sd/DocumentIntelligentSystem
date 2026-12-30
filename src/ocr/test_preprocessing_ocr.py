from src.data_loader import load_sroie_dataset
from src.preprocessing.image_processing import preprocess_image
from src.ocr.ocr_engine import extract_text

dataset = load_sroie_dataset()
sample = dataset["test"][0]

image = sample["image"]

print("\n========== ORIGINAL IMAGE OCR ==========\n")
print(extract_text(image))

processed_image = preprocess_image(image)

print("\n========== PREPROCESSED IMAGE OCR ==========\n")
print(extract_text(processed_image))

print("\n========== GROUND TRUTH ==========\n")
print(sample["entities"])