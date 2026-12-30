from src.data_loader import load_sroie_dataset


def inspect_word_data():
    dataset = load_sroie_dataset()

    sample_indices = [0, 2, 3]

    for index in sample_indices:
        sample = dataset["test"][index]

        print("\n" + "=" * 60)
        print(f"RECEIPT {index}")
        print("=" * 60)

        words = sample["words"]
        boxes = sample["bboxes"]

        print("\nWORD-LEVEL DATA:")

        for word, box in zip(words[:100], boxes[:100]):
            print(f"{word:<25} {box}")

        print("\nGROUND TRUTH:")

        for field, value in sample["entities"].items():
            print(f"{field}: {value}")


if __name__ == "__main__":
    inspect_word_data()