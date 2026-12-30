from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields


def normalize(value):
    if value is None:
        return ""

    return " ".join(str(value).lower().strip().split())


def evaluate():

    print("Loading SROIE dataset...")

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    fields = ["company", "date", "address", "total"]

    correct = {field: 0 for field in fields}
    total_samples = len(train_data)

    print(f"\nEvaluating {total_samples} training receipts...\n")

    for index, sample in enumerate(train_data):

        # Step 1: Perform OCR
        text = extract_text(sample["image"])

        # Step 2: Extract fields
        output = extract_fields(text)
        predictions = output["fields"]

        # Step 3: Get ground truth
        ground_truth = sample["entities"]

        # Step 4: Compare predictions
        for field in fields:

            predicted = normalize(predictions.get(field))
            actual = normalize(ground_truth.get(field))

            if predicted == actual:
                correct[field] += 1

        # Display progress
        if (index + 1) % 25 == 0:
            print(
                f"Processed {index + 1}/{total_samples} receipts"
            )

    # Step 5: Calculate accuracy
    print("\n========== TRAINING EVALUATION RESULTS ==========")

    for field in fields:

        accuracy = (correct[field] / total_samples) * 100

        print(
            f"{field.capitalize()} Accuracy: "
            f"{accuracy:.2f}% ({correct[field]}/{total_samples})"
        )

    overall = (
        sum(correct.values()) /
        (total_samples * len(fields))
    ) * 100

    print(f"\nOverall Field Accuracy: {overall:.2f}%")


if __name__ == "__main__":
    evaluate()