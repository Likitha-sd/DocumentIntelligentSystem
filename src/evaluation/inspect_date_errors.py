from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_date_from_words


def inspect_errors():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    errors = 0

    print("\n========== DATE EXTRACTION ERRORS ==========")

    for index, sample in enumerate(train_data):

        words = sample["words"]

        predicted = extract_date_from_words(words)
        actual = sample["entities"]["date"]

        if predicted != actual:

            errors += 1

            print("\n" + "=" * 55)
            print("RECEIPT:", index)

            print("\nPREDICTED:", predicted)
            print("ACTUAL:", actual)

            print("\nDATE-RELATED WORDS:")

            for word in words:
                if any(char.isdigit() for char in word):
                    print("-", word)

            if errors == 20:
                break

    print(f"\nInspected {errors} incorrect predictions.")


if __name__ == "__main__":
    inspect_errors()