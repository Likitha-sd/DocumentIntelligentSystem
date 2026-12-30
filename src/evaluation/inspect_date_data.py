from src.data_loader import load_sroie_dataset


def inspect_dates():

    dataset = load_sroie_dataset()
    train_data = dataset["train"]

    print("\n========== DATE INSPECTION ==========")

    for index in range(20):

        sample = train_data[index]

        print("\n" + "=" * 50)
        print(f"RECEIPT {index}")

        print("\nDATE-RELATED WORDS:")

        for word in sample["words"]:

            if any(char.isdigit() for char in word):
                print("-", word)

        print("\nGROUND-TRUTH DATE:")
        print(sample["entities"]["date"])


if __name__ == "__main__":
    inspect_dates()