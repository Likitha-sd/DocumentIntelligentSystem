from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields

dataset = load_sroie_dataset()

sample = dataset["test"][0]

text = extract_text(sample["image"])

predictions = extract_fields(text)

print("\nPREDICTED FIELDS:")
print(predictions)

print("\nGROUND TRUTH:")
print(sample["entities"])