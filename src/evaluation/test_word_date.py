from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_date_from_words


def normalize(value):
    if value is None:
        return ""

    return " ".join(str(value).lower().strip().split())


def test_date_extraction():

    dataset = load_sroie_dataset()

    train_data = dataset["train"]

    correct = 0
    total = len(train_data)

    for sample in train_data:

        predicted = extract_date_from_words(sample["words"])
        actual = sample["entities"]["date"]

        if normalize(predicted) == normalize(actual):
            correct += 1

    accuracy = correct / total * 100

    print("\nDATE EXTRACTION RESULTS")
    print(f"Correct: {correct}/{total}")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    test_date_extraction()