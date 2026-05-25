"""Multimodal collators used by training smoke paths."""


def collate_records(records: list[dict]) -> dict[str, list]:
    """Convert a list of records into a dictionary of lists."""

    output: dict[str, list] = {}
    for record in records:
        for key, value in record.items():
            output.setdefault(key, []).append(value)
    return output

