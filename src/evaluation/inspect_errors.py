from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields

def inspect_errors():
    dataset = load_sroie_dataset()
    test_data = dataset["test"]

    fields = ["company", "date", "address", "total"]
    errors_found = 0

    for index, sample in enumerate(test_data):
        text = extract_text(sample["image"])
        predictions = extract_fields(text)
        ground_truth = sample["entities"]

        failed_fields = []

        for field in fields:
            predicted = str(predictions.get(field) or "").strip().lower()
            actual = str(ground_truth.get(field) or "").strip().lower()

            if predicted != actual:
                failed_fields.append(field)

        if failed_fields:
            errors_found += 1

            print(f"\n{'=' * 55}")
            print(f"RECEIPT #{index}")
            print("Failed fields:", failed_fields)

            print("\nOCR TEXT:")
            print(text)

            print("\nPREDICTIONS:")
            print(predictions)

            print("\nGROUND TRUTH:")
            print(ground_truth)

        if errors_found == 10:
            break

if __name__ == "__main__":
    inspect_errors()