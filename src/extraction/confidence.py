def calculate_confidence(fields, validation):

    confidence = {}

    for field in fields:

        value = fields[field]

        if not value:
            confidence[field] = 0.0

        elif validation[field]:
            confidence[field] = 0.9

        else:
            confidence[field] = 0.4

    return confidence