from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields


def normalize(value):
    if value is None:
        return ""
    return " ".join(str(value).lower().strip().split())


def inspect_company_errors():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    errors_found = 0

    for index, sample in enumerate(train_data):

        text = extract_text(sample["image"])
        result = extract_fields(text)

        predicted = normalize(
            result["fields"].get("company")
        )

        actual = normalize(
            sample["entities"].get("company")
        )

        if predicted != actual:

            errors_found += 1

            print("\n" + "=" * 60)
            print(f"RECEIPT #{index}")

            print("\nOCR TEXT:")
            print(text)

            print("\nPREDICTED COMPANY:", predicted)
            print("ACTUAL COMPANY:", actual)

        if errors_found >= 20:
            break

    print("\nTotal incorrect companies inspected:", errors_found)


if __name__ == "__main__":
    inspect_company_errors()