from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields


def normalize(value):
    if value is None:
        return ""
    return str(value).strip().replace(",", ".")


def inspect_total_errors():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    errors_found = 0

    for index, sample in enumerate(train_data):

        text = extract_text(sample["image"])
        result = extract_fields(text)

        predicted = normalize(result["fields"]["total"])
        actual = normalize(sample["entities"].get("total"))

        if predicted != actual:

            errors_found += 1

            print("\n" + "=" * 60)
            print(f"RECEIPT #{index}")

            print("\nOCR TEXT:")
            print(text)

            print("\nPREDICTED TOTAL:", predicted)
            print("ACTUAL TOTAL:", actual)

        if errors_found >= 10:
            break

    print("\nTotal incorrect totals inspected:", errors_found)


if __name__ == "__main__":
    inspect_total_errors()