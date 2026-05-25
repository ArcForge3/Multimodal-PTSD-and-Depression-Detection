"""Person-level split enforcement."""

from __future__ import annotations

from collections import defaultdict

from screening_core.exceptions import ValidationError


def enforce_person_level_splits(rows: list[dict[str, str]]) -> dict[str, list[str]]:
    """Validate that each participant appears in only one split."""

    seen: dict[str, str] = {}
    splits: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        pid = row["participant_id"]
        split = row["split"]
        if pid in seen and seen[pid] != split:
            raise ValidationError(f"participant {pid} appears in {seen[pid]} and {split}")
        seen[pid] = split
        splits[split].append(row["session_id"])
    return dict(splits)


def create_group_splits(rows: list[dict[str, str]], seed: int = 17) -> dict[str, str]:
    """Create deterministic group splits when no canonical split is available."""

    participants = sorted({row["participant_id"] for row in rows})
    assignment: dict[str, str] = {}
    for idx, participant in enumerate(participants):
        assignment[participant] = "val" if idx % 5 == 0 else "train"
    return assignment

