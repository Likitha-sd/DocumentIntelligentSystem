import re

from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_address_from_words


def normalize_tokens(value):
    if not value:
        return set()

    return set(re.findall(r"[a-z0-9]+", str(value).lower()))


def test_address_extraction():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    exact_correct = 0
    total = len(train_data)

    total_overlap = 0
    total_actual_tokens = 0
    total_predicted_tokens = 0

    for sample in train_data:

        predicted = extract_address_from_words(sample["words"])
        actual = sample["entities"]["address"]

        if predicted and actual and predicted.strip().lower() == actual.strip().lower():
            exact_correct += 1

        predicted_tokens = normalize_tokens(predicted)
        actual_tokens = normalize_tokens(actual)

        overlap = predicted_tokens.intersection(actual_tokens)

        total_overlap += len(overlap)
        total_actual_tokens += len(actual_tokens)
        total_predicted_tokens += len(predicted_tokens)

    precision = (
        total_overlap / total_predicted_tokens * 100
        if total_predicted_tokens else 0
    )

    recall = (
        total_overlap / total_actual_tokens * 100
        if total_actual_tokens else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    print("\nADDRESS EXTRACTION RESULTS")
    print(f"Exact Match: {exact_correct}/{total} ({exact_correct / total * 100:.2f}%)")
    print(f"Token Precision: {precision:.2f}%")
    print(f"Token Recall: {recall:.2f}%")
    print(f"Token F1 Score: {f1:.2f}%")


if __name__ == "__main__":
    test_address_extraction()