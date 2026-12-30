import matplotlib.pyplot as plt

from src.data_loader import load_sroie_dataset
from src.preprocessing.image_processing import preprocess_image

dataset = load_sroie_dataset()
sample = dataset["train"][0]

original = sample["image"]
processed = preprocess_image(original)

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.imshow(original)
plt.title("Original Receipt")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(processed, cmap="gray")
plt.title("Preprocessed Receipt")
plt.axis("off")

plt.tight_layout()
plt.show()