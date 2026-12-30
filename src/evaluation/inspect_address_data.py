from src.data_loader import load_sroie_dataset


def inspect_addresses():
    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    for index in range(20):
        sample =  train_data[index]

        print("\n" + "=" * 60)
        print(f"RECEIPT {index}")

        print("\nDATASET WORDS:")
        print(" | ".join(sample["words"][:20]))

        print("\nGROUND-TRUTH ADDRESS:")
        print(sample["entities"]["address"])


if __name__ == "__main__":
    inspect_addresses()