# Intelligent Document Processing & Information Extraction System

An OCR-powered document intelligence system that processes receipt images, extracts textual information, and identifies key financial information using computer vision and rule-based information extraction.

## Overview

Receipts contain important information such as merchant details, transaction dates, addresses, subtotals, taxes, and final payable amounts.

However, extracting this information automatically is challenging because receipts have different layouts, inconsistent formatting, low image quality, OCR errors, and varying descriptions of monetary fields.

This project explores an automated document processing pipeline that converts receipt images into structured information.

The primary focus is developing a robust total-amount extraction system that can identify the correct payable amount from OCR-generated text, even when conventional labels and formatting are inconsistent.

**Project Status:** Ongoing Development

## Key Objectives

- Process receipt images using computer vision.
- Extract text and word-level bounding boxes using OCR.
- Reconstruct OCR text into meaningful rows.
- Identify monetary values and their associated labels.
- Distinguish between subtotal, total, cash, amount paid, and other monetary fields.
- Handle OCR errors and inconsistent receipt layouts.
- Convert unstructured receipt information into structured outputs.
- Evaluate extraction performance against annotated ground truth.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| OCR | Tesseract OCR |
| Image Processing | NumPy |
| Dataset | ICDAR 2019 SROIE |
| Dataset Access | Hugging Face Datasets |
| Data Processing | Python |
| Visualization | Matplotlib |

## Dataset

The project uses the **ICDAR 2019 SROIE (Scanned Receipt OCR and Information Extraction)** dataset.

Dataset: `jsdnrs/ICDAR2019-SROIE`

### Dataset Statistics

| Split | Receipt Images |
|---|---:|
| Training | 626 |
| Testing | 361 |
| Total | 987 |

### Available Annotations

The dataset provides:

- Receipt images.
- Company information.
- Transaction dates.
- Addresses.
- Total amounts.
- Word-level text annotations.
- Word-level bounding boxes.
- Image dimensions.

The annotations are used as ground truth for evaluating information extraction.

## System Architecture

```text
          RECEIPT IMAGE
                |
                v
       IMAGE PREPROCESSING
                |
                v
           TESSERACT
             OCR
                |
                v
       TEXT + BOUNDING BOXES
                |
                v
        ROW RECONSTRUCTION
                |
                v
      LABEL AND AMOUNT DETECTION
                |
                v
       CANDIDATE IDENTIFICATION
                |
                v
       CONTEXT-AWARE RANKING
                |
                v
       FINAL AMOUNT EXTRACTION
                |
                v
        STRUCTURED OUTPUT
                |
                v
       GROUND TRUTH EVALUATION
```

## Implementation

### 1. Dataset Exploration

Loaded the SROIE dataset using Hugging Face Datasets.

Inspected:

- Dataset structure and fields.
- Receipt images.
- Image dimensions.
- Ground-truth entities.
- OCR words.
- Bounding-box coordinates.

Visualized receipt images and their annotated bounding boxes to understand document layouts.

### 2. Image Preprocessing

Implemented image preprocessing using OpenCV.

The preprocessing workflow prepares receipt images for OCR extraction.

Operations include image loading, NumPy conversion, grayscale processing, and thresholding experiments.

### 3. OCR Text Extraction

Integrated Tesseract OCR to extract text from receipt images.

The OCR output includes:

- Recognized words.
- Confidence information.
- Word-level bounding boxes.

For example, an OCR operation on one receipt successfully extracted 117 words along with their bounding boxes.

### 4. Context-Aware Total Extraction

Developed an iterative rule-based extraction system to identify the correct total amount from OCR output.

Instead of simply selecting the largest monetary value, the system considers the surrounding text and the relationship between labels and amounts.

The extraction logic has evolved through multiple iterations.

Implemented improvements include:

- Label normalization.
- OCR text row reconstruction.
- Multiword label handling.
- Monetary amount extraction.
- Candidate ranking.
- Differentiating payable amounts from generic monetary values.
- Rounding-adjustment calculations.
- Handling AMT labels with amounts appearing on subsequent rows.
- Identifying abbreviated labels such as TOT.

### 5. Handling Real-World OCR Errors

Receipt layouts are inconsistent, and OCR can introduce errors.

The system investigates cases involving:

- Missing decimal points.
- Corrupted text.
- Incorrectly recognized monetary values.
- Multiple monetary amounts on the same receipt.
- Subtotal versus final payable amount.
- Missing conventional TOTAL labels.
- Amounts appearing on separate rows from their labels.

This makes context-aware extraction more important than simple keyword matching.

## Preliminary Evaluation

The system was evaluated using actual Tesseract OCR output on the 361 test receipts.

### V14 Evaluation

| Metric | Result |
|---|---:|
| Test receipts | 361 |
| Correct extractions | 123 |
| Incorrect extractions | 238 |
| Missing predictions | 95 |
| End-to-end exact-match accuracy | 34.07% |

A separate evaluation using dataset-provided OCR words achieved 84.49% accuracy with the V14 extraction logic.

**Important:** These are two different evaluation settings. The 84.49% result uses annotated dataset words, whereas 34.07% measures the more realistic OCR-to-extraction pipeline using actual Tesseract output.

The difference highlights how OCR errors significantly affect downstream information extraction.

### V15 Development

The next iteration introduced improvements to:

- Reconstruct OCR words into rows.
- Normalize different total-related labels.
- Rank payable and total candidates.
- Handle rounding adjustments.
- Match AMT labels with amounts on subsequent rows.

Diagnostic testing showed improvements on selected difficult receipts.

However, a complete V15 evaluation across all 361 test receipts is still pending.

## Current Challenges

The project currently investigates several difficult cases:

1. OCR corruption can make monetary amounts unreliable.
2. Receipts may contain multiple amounts, including subtotal, cash and final payable amount.
3. Some receipts use abbreviated labels instead of conventional TOTAL labels.
4. Monetary amounts may appear on different rows from their labels.
5. Some receipts require arithmetic adjustments to identify the final payable amount.
6. Different receipt layouts require more flexible extraction logic.

## Future Improvements

- Improve OCR accuracy through preprocessing experiments.
- Refine context-aware information extraction.
- Extend extraction to company names, transaction dates and addresses.
- Develop a structured JSON output pipeline.
- Implement comprehensive precision, recall and F1 evaluation.
- Compare different OCR and document understanding approaches.
- Build a FastAPI backend for document processing.
- Develop a simple interface for uploading receipts and viewing extracted information.

## Expected Output

The intended structured output is:

```json
{
    "company": "Example Store",
    "date": "25/12/2018",
    "address": "Example Address",
    "total": "193.00"
}
```

*Illustrative output format.*

## Key Learning Outcomes

- Working with real-world document datasets.
- Computer vision and image preprocessing.
- OCR integration and text extraction.
- Understanding word-level bounding boxes.
- Rule-based information extraction.
- Handling noisy and inconsistent data.
- Designing iterative extraction algorithms.
- Evaluating machine learning and information extraction pipelines.

## Disclaimer

This is an ongoing experimental document intelligence project. Reported results reflect specific preliminary extraction experiments and do not represent production-level performance.
