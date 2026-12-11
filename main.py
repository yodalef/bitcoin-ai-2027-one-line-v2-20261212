"""Emit a single forecast line for the 2027 Bitcoin-and-AI contest."""

import os
from pathlib import Path

# The call: scarce power, not payments, is where agents and miners collide.
# Scoring it needs only miner announcements plus year-end hash rate.
FORECAST = (
    "In 2027 AI tenants will outbid miners for power so often that five "
    "listed miners convert sites to AI hosting, holding Bitcoin hash-rate "
    "growth under 15% (60% confident)."
)
MAX_CHARS = 200


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if not 1 <= len(FORECAST) <= MAX_CHARS:
        raise ValueError(f"forecast is {len(FORECAST)} chars, limit {MAX_CHARS}")
    destination().write_text(FORECAST + "\n", encoding="utf-8")
    print(f"wrote {len(FORECAST)} characters")


if __name__ == "__main__":
    main()
