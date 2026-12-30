import easyocr
import numpy as np

# Initialize English OCR reader
reader = easyocr.Reader(['en'], gpu=False)

def extract_text_easyocr(image):

    image = np.array(image)

    results = reader.readtext(image)

    extracted_text = []

    for detection in results:
        text = detection[1]
        extracted_text.append(text)

    return "\n".join(extracted_text)