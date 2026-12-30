from datasets import load_dataset
from pathlib import Path

def load_sroie_dataset():
    print("Loading SROIE dataset...")

    dataset = load_dataset("jsdnrs/ICDAR2019-SROIE")

    print("\nDataset loaded successfully!")

    for split in dataset:
        print(f"{split}: {len(dataset[split])} samples")

    return dataset

def inspect_sample(sample):

    print("\n--- IMAGE INFORMATION ---")
    print("Image size:", sample["image_size"])

    print("\n--- OCR WORDS ---")
    print(sample["words"][:30])

    print("\n--- BOUNDING BOXES ---")
    print(sample["bboxes"][:5])

    print("\n--- GROUND TRUTH ---")
    for field, value in sample["entities"].items():
        print(f"{field}: {value}")


if __name__ == "__main__":

    dataset = load_sroie_dataset()

    sample = dataset["train"][0]

    inspect_sample(sample)