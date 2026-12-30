from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Output directory
OUTPUT_DIR = BASE_DIR / "outputs"

# OCR configuration
OCR_ENGINE = "tesseract"
OCR_LANGUAGE = "eng"

# Document configuration
SUPPORTED_FORMATS = [".jpg", ".jpeg", ".png", ".pdf"]

# Extraction fields
TARGET_FIELDS = [
    "company",
    "date",
    "address",
    "total"
]

# Model configuration
MODEL_NAME = "microsoft/layoutlmv3-base"