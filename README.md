# DocuMind AI – Intelligent Document Processing & Information Extraction

An OCR-powered document intelligence system that converts receipt images into structured information using image preprocessing, text recognition, and rule-based information extraction.

## DocuMind AI – Main Interface

<img width="1718" height="899" alt="screenshot-179862841199_pic" src="https://github.com/user-attachments/assets/918215a7-df41-4a04-9533-6e064e8d0aca" />


## Overview

Receipts contain valuable information such as merchant names, transaction dates, addresses, and payable amounts. However, extracting these details automatically is challenging because receipts differ in layout, formatting, image quality, and text positioning.

DocuMind AI aims to automate this process by combining Optical Character Recognition (OCR), document processing, and information extraction.

<img width="1862" height="902" alt="screenshot-1798628390409" src="https://github.com/user-attachments/assets/1e2e2ea8-6cc6-457c-805b-5376d1ed901e" />

The project has two complementary components:

- **Research and experimentation:** Exploring the ICDAR 2019 SROIE dataset, OCR performance, and context-aware information extraction.
- **Application development:** Building an interactive document processing system with a FastAPI backend, Streamlit frontend, structured JSON output, validation, and database storage.

## Key Features

- Upload receipt images through an interactive interface.
- Extract text using Tesseract OCR.
- Apply image preprocessing to improve text recognition.
- Extract company name, date, address, and total amount.
- Generate structured JSON output.
- Validate extracted information.
- Display heuristic confidence indicators.
- Store processed receipt records in SQLite.
- Access the extraction API through FastAPI and its interactive documentation.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| OCR | Tesseract OCR |
| Numerical Processing | NumPy |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | SQLite |
| Dataset | ICDAR 2019 SROIE |
| Dataset Access | Hugging Face Datasets |
| Data Processing | Python |
| Development Environment | VS Code |

## System Architecture

```text
                USER
                 |
                 v
        STREAMLIT FRONTEND
                 |
                 v
          FASTAPI BACKEND
                 |
                 v
         IMAGE PROCESSING
                 |
                 v
             OCR ENGINE
            (Tesseract)
                 |
                 v
       TEXT + WORD POSITIONS
                 |
                 v
       INFORMATION EXTRACTION
          (Rule-Based)
                 |
                 v
       STRUCTURED JSON OUTPUT
                 |
          +------+------+
          |             |
          v             v
      VALIDATION    CONFIDENCE
          |         ANALYSIS
          +------+------+
                 |
                 v
          SQLITE DATABASE
                 |
                 v
        RESULTS TO FRONTEND
```

## Application Interface

The Streamlit interface provides:

- Receipt image upload.
- Receipt preview.
- Extraction results.
- Validation results.
- Confidence analysis.
- Raw JSON inspection.
- Option to process another receipt.

The FastAPI backend handles document processing and exposes the `/extract` endpoint.

## Extracted Information

The current extraction pipeline targets four fields:

| Field | Description |
|---|---|
| Company | Merchant or business name |
| Date | Transaction date |
| Address | Receipt address |
| Total | Final payable amount |

### Example JSON Output

```json
{
    "company": "Example Store",
    "date": "25/12/2018",
    "address": "Example Address",
    "total": "193.00"
}
```

*Illustrative output format.*

## Research and Dataset Exploration

The research component uses the **ICDAR 2019 SROIE (Scanned Receipt OCR and Information Extraction)** dataset.

Dataset: `jsdnrs/ICDAR2019-SROIE`

### Dataset Statistics

| Split | Receipt Images |
|---|---:|
| Training | 626 |
| Testing | 361 |
| Total | 987 |

The dataset provides:

- Receipt images.
- Company names.
- Transaction dates.
- Addresses.
- Total amounts.
- OCR words.
- Word-level bounding boxes.
- Image dimensions.

These annotations support experimentation and evaluation of information extraction methods.

## Implementation and Development

### 1. Image Preprocessing

Implemented image preprocessing to prepare receipt images for OCR.

Operations include:

- Image loading.
- Grayscale conversion.
- Image resizing.
- Contrast and sharpness enhancement.
- Noise reduction.

### 2. OCR Integration

Integrated Tesseract OCR to recognize text from receipt images.

The OCR pipeline extracts text and word-level positional information, which can support downstream extraction.

### 3. Rule-Based Information Extraction

Developed an iterative extraction pipeline to identify:

- Company names.
- Transaction dates.
- Addresses.
- Total payable amounts.

The extraction system uses predefined patterns, keywords, text context, and positional information.

The total extraction experiments also investigate:

- Label normalization.
- Multiword label handling.
- Monetary value identification.
- Candidate ranking.
- Subtotal versus total differentiation.
- OCR errors.
- Amounts appearing on subsequent rows.
- Rounding adjustments.

**Current approach:** Rule-based extraction. The application does not yet use a trained end-to-end document understanding model.

### 4. Validation and Confidence Analysis

The application includes validation checks for extracted fields.

It also displays heuristic confidence indicators based on extraction and validation outcomes.

These indicators are rule-based estimates, not calibrated statistical probabilities.

### 5. Backend and Database

The FastAPI backend processes uploaded receipt images and returns structured extraction results.

SQLite is used to store processed receipt records.

### 6. Frontend

The Streamlit frontend provides an interactive interface for uploading receipts, viewing extracted information, examining validation results, and inspecting raw JSON.

## Experimental Evaluation

The research notebook contains preliminary experiments on the SROIE test dataset.

### V14: Total Amount Extraction

Evaluation using actual Tesseract OCR output:

| Metric | Result |
|---|---:|
| Test receipts | 361 |
| Correct extractions | 123 |
| Incorrect extractions | 238 |
| Missing predictions | 95 |
| Exact-match accuracy | 34.07% |

A separate evaluation using dataset-provided OCR words achieved **84.49% accuracy** with the V14 extraction logic.

These results represent different evaluation settings:

- **34.07%:** End-to-end evaluation using actual Tesseract OCR output.
- **84.49%:** Extraction evaluation using dataset-provided OCR words.

The difference demonstrates how OCR errors can affect downstream information extraction.

### V15: Extraction Improvements

Subsequent development introduced improvements involving:

- OCR row reconstruction.
- Label normalization.
- Candidate ranking.
- Rounding adjustment handling.
- Multi-row label and amount matching.

A complete V15 evaluation across all 361 test receipts was pending in the original experiment.

The application and research notebook should therefore be considered separate development and evaluation components.

## Current Limitations

- OCR errors can affect extraction accuracy.
- Different receipt layouts make field identification difficult.
- Rule-based extraction depends on predefined patterns and heuristics.
- Company and address extraction can be inconsistent.
- Confidence indicators are not calibrated probabilities.
- The system has not yet been validated as a production-ready solution across diverse document types.

## Future Improvements

- Evaluate the application on a broader collection of receipts.
- Improve OCR accuracy and robustness.
- Improve generalization across receipt layouts.
- Compare rule-based extraction with trained machine learning approaches.
- Explore LayoutLM and other document understanding architectures.
- Improve company, date, address, and total extraction.
- Develop comprehensive precision, recall, and F1 evaluation.
- Improve confidence estimation.
- Extend support to additional document types.

## Running the Application

### 1. Clone the Repository

```bash
git clone https://github.com/Likitha-sd/DocumentIntelligentSystem.git
cd DocumentIntelligentSystem
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Install Tesseract OCR separately and ensure it is accessible to the application.

### 5. Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Streamlit Frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

Open the application:

`http://localhost:8501`

## Project Structure

```text
Document_Intelligence_project/
│
├── backend/
│   ├── database.py
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── src/
│   ├── extraction/
│   ├── ocr/
│   ├── preprocessing/
│   └── validation/
│
├── tests/
│
├── outputs/
│
├── config.py
├── requirements.txt
├── .gitignore
├── DocumentIntelligentSystem.ipynb
└── README.md
```

## Learning Outcomes

- Working with real-world document datasets.
- Computer vision and image preprocessing.
- OCR integration and text recognition.
- Understanding word-level bounding boxes.
- Rule-based information extraction.
- Handling noisy and inconsistent document data.
- Developing REST APIs using FastAPI.
- Building interactive applications using Streamlit.
- Storing structured data using SQLite.
- Evaluating information extraction pipelines.

## Disclaimer

DocuMind AI is an ongoing experimental project. The current application primarily uses OCR and rule-based extraction. Reported evaluation results correspond to specific research experiments and should not be interpreted as production-level performance.
