from src.data_loader import load_sroie_dataset
from src.extraction.word_based import extract_address_from_words


def inspect_errors():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    inspected = 0

    print("\n========== ADDRESS EXTRACTION ERRORS ==========")

    for index, sample in enumerate(train_data):

        predicted = extract_address_from_words(sample["words"])
        actual = sample["entities"]["address"]

        if (
            not predicted
            or predicted.strip().lower() != actual.strip().lower()
        ):

            print("\n" + "=" * 60)
            print("RECEIPT:", index)
            print("PREDICTED:", predicted)
            print("ACTUAL:", actual)
            print("\nDATASET WORDS:")

            print(" | ".join(sample["words"][:25]))

            inspected += 1

        if inspected == 15:
            break


if __name__ == "__main__":
    inspect_errors()