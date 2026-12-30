from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_company_from_words


def inspect_errors():

    dataset = load_sroie_dataset()
    test_data = dataset["test"]

    count = 0

    for index, sample in enumerate(test_data):

        words = sample["words"]

        predicted = extract_company_from_words(words)
        actual = sample["entities"]["company"]

        if predicted and predicted.strip().lower() == actual.strip().lower():
            continue

        print("\n" + "=" * 60)
        print(f"RECEIPT: {index}")

        print("\nFIRST 12 WORDS:")
        for word in words[:12]:
            print("-", word)

        print("\nPREDICTED:", predicted)
        print("ACTUAL:", actual)

        count += 1

        if count == 15:
            break


if __name__ == "__main__":
    inspect_errors()