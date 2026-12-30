from src.data_loader import load_sroie_dataset
from src.extraction.rule_based import extract_fields


def normalize(value):
    if value is None:
        return ""

    return " ".join(
        str(value).lower().strip().split()
    )


def evaluate():
    dataset = load_sroie_dataset()
    test_data = dataset["test"]

    fields = ["company", "date", "address", "total"]

    correct = {field: 0 for field in fields}
    total_samples = len(test_data)

    for index, sample in enumerate(test_data):

        # Use dataset-provided OCR words instead of Tesseract
        text = "\n".join(sample["words"])

        predictions = extract_fields(text)
        ground_truth = sample["entities"]

        for field in fields:
            predicted = normalize(predictions.get(field))
            actual = normalize(ground_truth.get(field))

            if predicted == actual:
                correct[field] += 1

        if (index + 1) % 50 == 0:
            print(f"Processed {index + 1}/{total_samples}")

    print("\n====== WORD-BASED EXTRACTION RESULTS ======")

    for field in fields:
        accuracy = correct[field] / total_samples * 100

        print(
            f"{field.capitalize()} Accuracy: "
            f"{accuracy:.2f}% "
            f"({correct[field]}/{total_samples})"
        )

    overall = (
        sum(correct.values()) /
        (total_samples * len(fields))
    ) * 100

    print(f"\nOverall Field Accuracy: {overall:.2f}%")


if __name__ == "__main__":
    evaluate()