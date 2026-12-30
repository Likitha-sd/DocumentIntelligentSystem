import cv2
import numpy as np

def preprocess_image(image):

    # Convert PIL image to NumPy array
    image = np.array(image)

    # Convert RGB to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    # Enlarge image for better text recognition
    resized = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    return resized