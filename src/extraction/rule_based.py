import re

from src.extraction.validation import validate_fields
from src.extraction.confidence import calculate_confidence


# ==================================================
# 1. DATE EXTRACTION
# ==================================================

def extract_date(text):

    date_patterns = [
        r"\b\d{2}/\d{2}/\d{4}\b",
        r"\b\d{2}/\d{2}/\d{2}\b",
        r"\b\d{2}-\d{2}-\d{4}\b",
        r"\b\d{2}-\d{2}-\d{2}\b",
        r"\b\d{4}-\d{2}-\d{2}\b"
    ]

    for pattern in date_patterns:

        match = re.search(pattern, text)

        if match:
            return match.group()

    return None


# ==================================================
# 2. TOTAL EXTRACTION
# ==================================================

def extract_total(lines):

    amount_pattern = re.compile(
        r"(?<!\d)\$?\s*\d+[.,]\s*\d{1,2}\b"
    )

    keyword_scores = {
        "GRAND TOTAL": 25,
        "TOTAL AMOUNT PAYABLE": 24,
        "AMOUNT PAYABLE": 23,
        "TAKE OUT TOTAL": 22,
        "TOTAL INCLUSIVE": 20,
        "TOTAL INCL": 20,
        "TOTAL ROUNDED": 18,
        "TOTAL SALES": 16,
        "TOTAL AMOUNT": 15,
        "TOTAL": 10
    }

    negative_keywords = [
        "SUBTOTAL",
        "SUB TOTAL",
        "CASH",
        "CHANGE",
        "DISCOUNT",
        "ROUNDING",
        "TOTAL GST",
        "TOTAL TAX",
        "SALES TX",
        "EXCLUDING GST",
        "EXCL OF GST"
    ]

    candidates = []

    for line in lines:

        upper_line = line.upper()

        normalized_line = re.sub(
            r"[^A-Z0-9 ]",
            " ",
            upper_line
        )

        normalized_line = re.sub(
            r"\s+",
            " ",
            normalized_line
        ).strip()

        matches = list(amount_pattern.finditer(line))

        if not matches:
            continue

        score = 0

        for keyword, weight in keyword_scores.items():

            if keyword in normalized_line:
                score = max(score, weight)

        for keyword in negative_keywords:

            if keyword in normalized_line:
                score -= 30

        if score <= 0:
            continue

        for match in matches:

            amount = match.group()

            amount = amount.replace("$", "")
            amount = re.sub(r"\s+", "", amount)
            amount = amount.replace(",", ".")

            candidates.append({
                "amount": amount,
                "score": score
            })

    if not candidates:
        return None

    best_candidate = max(
        candidates,
        key=lambda candidate: candidate["score"]
    )

    return best_candidate["amount"]


# ==================================================
# 3. COMPANY EXTRACTION
# ==================================================
def extract_company(lines):

    company_candidates = []

    business_keywords = [
        "TRADING", "ENTERPRISE", "RESTAURANT",
        "RESTORAN", "HARDWARE", "ELECTRICAL",
        "MOTOR", "MARKETING", "GIFT", "DECO",
        "GALLERY", "RETAIL", "SHOP", "MART",
        "MARKET", "STATIONERY", "BOOKS",
        "PETRO", "SPEED", "PERNIAGAAN",
        "SUPERMARKET", "SANDWICHES", "SALADS"
    ]

    legal_keywords = [
        "SDN", "BHD", "BERHAD",
        "LIMITED", "LTD", "INC", "PTY"
    ]

    skip_keywords = [
        "INVOICE", "RECEIPT", "TAX",
        "CASH", "DATE", "TEL", "PHONE",
        "FAX", "GST", "JALAN", "STREET",
        "ROAD", "LOT", "TOTAL", "SUBTOTAL",
        "CASHIER", "NO."
    ]

    for index, line in enumerate(lines[:8]):

        # Remove unwanted OCR characters at the beginning.
        cleaned_line = re.sub(
            r"^[^A-Za-z]+",
            "",
            line.strip()
        )

        upper_line = cleaned_line.upper()

        if len(upper_line) < 4:
            continue

        if any(word in upper_line for word in skip_keywords):
            continue

        if not re.search(r"[A-Z]{2,}", upper_line):
            continue

        words = upper_line.split()

        if len(words) < 2:
            continue

        score = 40 - (index * 5)

        if any(word in upper_line for word in business_keywords):
            score += 12

        if any(word in upper_line for word in legal_keywords):
            score += 18

        if re.search(r"PERN[I1L]I?AGA[A-Z]*", upper_line):
            score += 15

        if cleaned_line.isupper():
            score += 4

        score += min(len(words), 5)

        digit_count = sum(
            char.isdigit() for char in upper_line
        )

        if digit_count > 3:
            score -= 10

        company_candidates.append(
            (score, index, cleaned_line)
        )

    if not company_candidates:
        return None

    company_candidates.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return company_candidates[0][2]

# ==================================================
# 4. ADDRESS EXTRACTION
# ==================================================

def extract_address(lines, text):

    # First: explicitly labelled address.

    address_match = re.search(
        r"(?im)^\s*ADDRESS\s*:\s*(.+?)\s*$",
        text
    )

    if address_match:
        return address_match.group(1).strip()

    # Second: US address with state and ZIP code.

    us_state_pattern = (
        r"\b(AL|AK|AZ|AR|CA|CO|CT|DE|FL|GA|HI|ID|IL|"
        r"IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|"
        r"NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|"
        r"RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY)\b"
    )

    for index, line in enumerate(lines):

        if re.search(
            us_state_pattern + r"\s+\d{5}(?:-\d{4})?",
            line,
            re.IGNORECASE
        ):

            address_parts = []

            # Include the preceding street/building line.
            if index > 0:

                previous_line = lines[index - 1]

                if re.search(r"\d", previous_line):
                    address_parts.append(previous_line)

            address_parts.append(line)

            return ", ".join(address_parts)

    # Third: conventional street addresses.

    address_start = re.compile(
        r"\b(JALAN|STREET|ROAD|BANDAR|LOT|KM)\b",
        re.IGNORECASE
    )

    stop_patterns = [
        r"\bTELP?\b",
        r"\bPHONE\b",
        r"\bFAX\b",
        r"\bEMAIL\b",
        r"\bRECEIPT\b",
        r"\bINVOICE\b",
        r"\bTOTAL\b",
        r"\bCASH\b"
    ]

    address_lines = []
    capturing = False

    for line in lines:

        upper_line = line.upper()

        if not capturing and address_start.search(line):
            capturing = True

        if not capturing:
            continue

        if any(
            re.search(pattern, upper_line)
            for pattern in stop_patterns
        ):
            break

        address_lines.append(line)

    if address_lines:
        return " ".join(address_lines)

    return None


# ==================================================
# 5. MAIN FIELD EXTRACTION
# ==================================================

def extract_fields(text):

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    result = {
        "company": None,
        "date": None,
        "address": None,
        "total": None
    }

    # Extract individual fields.

    result["date"] = extract_date(text)

    result["total"] = extract_total(lines)

    result["company"] = extract_company(lines)

    result["address"] = extract_address(lines, text)

    # Validation.

    validation = validate_fields(result)

    # Confidence calculation.

    confidence = calculate_confidence(
        result,
        validation
    )

    return {
        "fields": result,
        "validation": validation,
        "confidence": confidence
    }