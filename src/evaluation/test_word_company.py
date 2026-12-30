from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_company_from_words


def test_company_extraction():

    dataset = load_sroie_dataset()
    test_data = dataset["train"]

    correct = 0

    for index, sample in enumerate(test_data):

        predicted = extract_company_from_words(
            sample["words"]
        )

        actual = sample["entities"]["company"]

        if predicted and predicted.strip().lower() == actual.strip().lower():
            correct += 1

    accuracy = correct / len(test_data) * 100

    print("\nCOMPANY EXTRACTION RESULTS")
    print(f"Correct: {correct}/{len(test_data)}")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    test_company_extraction()