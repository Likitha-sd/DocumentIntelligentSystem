from src.data_loader import load_sroie_dataset
from src.ocr.ocr_engine import extract_words_with_positions
from src.ocr.layout import group_words_into_lines


def normalize(text):
    if not text:
        return ""
    return " ".join(str(text).lower().strip().split()).rstrip("., ")


def extract_address(lines):

    address_lines = []

    start_keywords = (
        "NO ", "NO.", "LOT ", "JALAN ",
        "JLN ", "STREET ", "ROAD "
    )

    end_keywords = (
        "TEL:", "PHONE", "FAX", "EMAIL",
        "TAX INVOICE", "INVOICE", "DATE",
        "CASHIER", "GST"
    )

    collecting = False

    for line in lines:

        text = line["text"].strip()
        upper = text.upper()

        if not collecting:
            if upper.startswith(start_keywords):
                collecting = True
                address_lines.append(text)
            continue

        if any(keyword in upper for keyword in end_keywords):
            break

        address_lines.append(text)

    return " ".join(address_lines)


def evaluate():

    dataset = load_sroie_dataset()
    correct = 0
    total = len(dataset["train"])

    for index, sample in enumerate(dataset["train"]):

        words = extract_words_with_positions(sample["image"])
        lines = group_words_into_lines(words)

        predicted = extract_address(lines)
        actual = sample["entities"]["address"]

        if normalize(predicted) == normalize(actual):
            correct += 1

        if (index + 1) % 100 == 0:
            print(f"Processed {index + 1}/{total}")

    print("\nSPATIAL ADDRESS EVALUATION")
    print(f"Correct: {correct}/{total}")
    print(f"Accuracy: {correct / total * 100:.2f}%")


if __name__ == "__main__":
    evaluate()