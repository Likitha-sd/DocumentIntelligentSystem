import json


def generate_json(extraction_result):

    return json.dumps(
        extraction_result,
        indent=4,
        ensure_ascii=False
    )