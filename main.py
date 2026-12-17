"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "I'm your router, and I don't die at 11:47, I rescue Linh: that's when "
    "her mother-in-law video-calls about grandchildren, so I drop the "
    "connection — tomorrow Linh owes me a fake outage for Sunday too."
)

# Competition gate: UTF-8 text of 1 to 280 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise if the line would fail the competition gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def output_path() -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    # Readback guard: what landed on disk must be exactly the gated line.
    written = path.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError(f"readback mismatch: {written!r} != {LINE!r}")
    validate(written)
    print(f"wrote {path} ({len(written)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
