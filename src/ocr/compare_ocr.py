from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.ocr.easyocr_engine import extract_text_easyocr

# Load dataset
dataset = load_sroie_dataset()

# Select one receipt
sample = dataset["test"][0]
image = sample["image"]

# Tesseract
print("\n========== TESSERACT OCR ==========\n")
tesseract_result = extract_text(image)
print(tesseract_result)

# EasyOCR
print("\n========== EASYOCR ==========\n")
easyocr_result = extract_text_easyocr(image)
print(easyocr_result)

# Ground truth
print("\n========== GROUND TRUTH ==========\n")
print(sample["entities"])