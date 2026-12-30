from PIL import Image

from src.ocr.ocr_engine import extract_words_with_positions
from src.ocr.layout import group_words_into_lines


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


if __name__ == "__main__":

    image = Image.open("outputs/test_receipt.jpg")

    words = extract_words_with_positions(image)
    lines = group_words_into_lines(words)

    address = extract_address(lines)

    print("\nEXTRACTED ADDRESS:")
    print(address)