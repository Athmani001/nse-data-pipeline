from collections import defaultdict
import pandas as pd


def reconstruct_table(results, y_threshold=12):
    """
    Group OCR results into rows using their Y coordinate.
    """

    rows = defaultdict(list)

    for bbox, text, confidence in results:

        x = bbox[0][0]
        y = bbox[0][1]

        row_key = round(y / y_threshold)

        rows[row_key].append((x, text))

    final_rows = []

    for row in sorted(rows):

        columns = sorted(rows[row], key=lambda item: item[0])

        final_rows.append(
            [text for _, text in columns]
        )

    return pd.DataFrame(final_rows)