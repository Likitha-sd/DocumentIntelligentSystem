from datetime import datetime


def validate_fields(fields):

    validation = {}

    # ==============================================
    # COMPANY VALIDATION
    # ==============================================

    company = fields.get("company")

    validation["company"] = (
        isinstance(company, str)
        and len(company.strip()) >= 2
    )

    # ==============================================
    # DATE VALIDATION
    # ==============================================

    date = fields.get("date")

    valid_date = False

    if date:

        formats = [
            "%d/%m/%Y",
            "%d/%m/%y",
            "%m/%d/%Y",
            "%m/%d/%y",
            "%d-%m-%Y",
            "%d-%m-%y",
            "%m-%d-%Y",
            "%m-%d-%y",
            "%Y-%m-%d"
        ]

        for fmt in formats:

            try:

                parsed_date = datetime.strptime(
                    date.strip(),
                    fmt
                )

                if (
                    1990 <= parsed_date.year
                    <= datetime.now().year + 1
                ):

                    valid_date = True
                    break

            except ValueError:
                continue

    validation["date"] = valid_date

    # ==============================================
    # ADDRESS VALIDATION
    # ==============================================

    address = fields.get("address")

    validation["address"] = (
        isinstance(address, str)
        and len(address.strip()) >= 5
    )

    # ==============================================
    # TOTAL VALIDATION
    # ==============================================

    total = fields.get("total")

    valid_total = False

    if total is not None:

        try:

            amount = float(
                total.replace(",", ".")
            )

            valid_total = amount >= 0

        except (ValueError, AttributeError):
            pass

    validation["total"] = valid_total

    return validation