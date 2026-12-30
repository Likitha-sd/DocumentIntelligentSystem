import re


def extract_company_from_words(words):

    if not words:
        return None

    candidates = []

    business_patterns = [
        r"\bSDN\.?\s*BHD\.?\b",
        r"\bS/B\b",
        r"\bENTERPRISE\b",
        r"\bBERHAD\b",
        r"\bLTD\b",
        r"\bLIMITED\b",
        r"\bINC\b",
        r"\bCORPORATION\b",
        r"\bPHARMACY\b",
        r"\bMARKETING\b",
        r"\bTRADING\b",
        r"\bRESTAURANT\b",
    ]

    ignored_patterns = [
        r"^\d+$",
        r"^\(.*\)$",
        r"^COPY$",
        r"^TAX INVOICE$",
        r"^SIMPLIFIED TAX INVOICE$",
        r"^CASH BILL$",
        r"^RECEIPT$",
        r"^RESTAURANT$",
    ]

    for index, word in enumerate(words[:15]):

        text = word.strip()
        upper_text = text.upper()

        if any(
            re.search(pattern, upper_text)
            for pattern in ignored_patterns
        ):
            continue

        if len(text) < 4:
            continue

        score = 0

        # Business suffix or identity
        if any(
            re.search(pattern, upper_text)
            for pattern in business_patterns
        ):
            score += 10

        # Early receipt position
        score += max(0, 8 - index)

        # Penalize registration numbers
        if re.search(r"\(\d+[-A-Z]+\)", upper_text):
            score -= 4

        # Penalize obvious invoice-related text
        if any(
            keyword in upper_text
            for keyword in ["GST", "INVOICE", "TEL:", "EMAIL"]
        ):
            score -= 10

        candidates.append((score, index, text))

    if not candidates:
        return None

    candidates.sort(key=lambda item: item[0], reverse=True)

    return candidates[0][2]

def extract_date_from_words(words):

    date_pattern = re.compile(
        r"\b(?:"
        r"\d{2}/\d{2}/\d{4}|"
        r"\d{2}/\d{2}/\d{2}|"
        r"\d{2}-\d{2}-\d{2,4}|"
        r"\d{4}-\d{2}-\d{2}|"
        r"\d{1,2}/\d{1,2}/\d{4}|"
        r"\d{1,2}\s+"
        r"(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)"
        r"\s+\d{2,4}"
        r")\b",
        re.IGNORECASE
    )

    for word in words:
        match = date_pattern.search(word)

        if match:
            return match.group()

    return None

def extract_address_from_words(words):

    if not words:
        return None

    address_start_patterns = [
        r"^NO\.?\s*\d",
        r"^LOT\s+\d",
        r"^LEVEL\s+\d",
        r"^\d{1,4}$",
        r"\bJALAN\b",
        r"\bJLN\b",
        r"\bROAD\b",
        r"\bSTREET\b",
    ]

    stop_patterns = [
        r"\bTEL\b",
        r"\bFAX\b",
        r"\bGST\b",
        r"\bTAX INVOICE\b",
        r"\bRECEIPT\b",
        r"\bCASHIER\b",
        r"\bDATE\b",
        r"\bTIME\b",
        r"\bINVOICE\b",
        r"\bDOCUMENT NO\b",
        r"\bCASH BILL\b",
        r"\bEMAIL\b",
        r"\bCOMPANY REG\b",
        r"\bGST REG\b",
    ]

    start_index = None

    for index, word in enumerate(words[:25]):

        upper_word = word.strip().upper()

        if any(
            re.search(pattern, upper_word)
            for pattern in address_start_patterns
        ):
            start_index = index
            break

    if start_index is None:
        return None

    address_parts = []

    for word in words[start_index:start_index + 12]:

        upper_word = word.upper()

        if any(
            re.search(pattern, upper_word)
            for pattern in stop_patterns
        ):
            break

        address_parts.append(word.strip())

    return " ".join(address_parts) if address_parts else None

def extract_fields_from_words(sample):

    words = sample["words"]

    return {
        "company": extract_company_from_words(words),
        "date": extract_date_from_words(words),
        "address": extract_address_from_words(words),
        "total": None
    }