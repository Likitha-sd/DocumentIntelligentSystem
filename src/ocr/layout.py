def group_words_into_lines(words):

    grouped = {}

    for word in words:
        key = (
            word["block_num"],
            word["par_num"],
            word["line_num"]
        )

        if key not in grouped:
            grouped[key] = []

        grouped[key].append(word)

    lines = []

    for key, line_words in grouped.items():

        # Arrange words from left to right
        line_words.sort(key=lambda w: w["x"])

        text = " ".join(w["text"] for w in line_words)

        lines.append({
            "text": text,
            "x": min(w["x"] for w in line_words),
            "y": min(w["y"] for w in line_words),
            "words": line_words
        })

    # Arrange lines from top to bottom
    lines.sort(key=lambda line: line["y"])

    return lines