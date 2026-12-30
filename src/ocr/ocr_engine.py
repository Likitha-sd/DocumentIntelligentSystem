import pytesseract
from pytesseract import Output
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def preprocess_image(image):
    """
    Prepare receipt image to improve OCR readability.
    """

    image = image.convert("RGB")

    # Convert to grayscale
    image = ImageOps.grayscale(image)

    # Increase image resolution
    width, height = image.size
    image = image.resize(
        (width * 2, height * 2),
        Image.Resampling.LANCZOS
    )

    # Improve contrast and sharpness
    image = ImageEnhance.Contrast(image).enhance(1.8)
    image = ImageEnhance.Sharpness(image).enhance(1.5)

    # Reduce minor image noise
    image = image.filter(ImageFilter.MedianFilter(size=3))

    return image


def extract_text(image):
    """
    Extract text using original and preprocessed images.
    """

    processed_image = preprocess_image(image)

    configurations = [
        "--oem 3 --psm 6",
        "--oem 3 --psm 4"
    ]

    results = []

    for config in configurations:
        text = pytesseract.image_to_string(
            processed_image,
            lang="eng",
            config=config
        )

        results.append(text)

    # Select the result containing more recognized text.
    best_text = max(results, key=lambda text: len(text.strip()))

    return best_text


def extract_words_with_positions(image):
    """
    Extract recognized words with their positions and confidence.
    """

    processed_image = preprocess_image(image)

    data = pytesseract.image_to_data(
        processed_image,
        lang="eng",
        config="--oem 3 --psm 6",
        output_type=Output.DICT
    )

    words = []

    for i in range(len(data["text"])):
        text = data["text"][i].strip()

        if not text:
            continue

        words.append({
            "text": text,
            "x": data["left"][i],
            "y": data["top"][i],
            "width": data["width"][i],
            "height": data["height"][i],
            "confidence": data["conf"][i],
            "block_num": data["block_num"][i],
            "par_num": data["par_num"][i],
            "line_num": data["line_num"][i]
        })

    return words