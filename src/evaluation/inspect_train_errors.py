from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields


def normalize(value):
    if value is None:
        return ""

    return " ".join(str(value).lower().strip().split())


def inspect_errors():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    fields = ["company", "date", "address", "total"]

    errors_found = 0

    for index, sample in enumerate(train_data):

        text = extract_text(sample["image"])

        result = extract_fields(text)

        # Correctly access the nested fields dictionary
        predictions = result["fields"]

        ground_truth = sample["entities"]

        failed_fields = []

        for field in fields:

            predicted = normalize(predictions.get(field))
            actual = normalize(ground_truth.get(field))

            if predicted != actual:
                failed_fields.append(field)

        if failed_fields:

            errors_found += 1

            print("\n" + "=" * 60)
            print(f"RECEIPT #{index}")
            print("Failed fields:", failed_fields)

            print("\nOCR TEXT:")
            print(text)

            print("\nPREDICTIONS:")
            print(predictions)

            print("\nGROUND TRUTH:")
            print(ground_truth)

        if errors_found >= 10:
            break

    print(f"\nTotal receipts inspected: {index + 1}")
    print(f"Receipts with errors: {errors_found}")


if __name__ == "__main__":
    inspect_errors()