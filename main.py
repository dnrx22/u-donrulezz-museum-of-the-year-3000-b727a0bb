"""Museum of the Year 3000 — one-line museum label.

Writes a single museum label to entry.txt: the label a museum in the
year 3000 places next to an ordinary object from today (a parking
meter). Deterministic, stdlib only, no network.
"""

import os
import sys

LINE = (
    "Parking meter, c. 2024: a box that charged humans rent for "
    "standing still, then fined them for standing still too long."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Validate the label before writing it anywhere."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} Unicode code points, over the "
            f"{MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
