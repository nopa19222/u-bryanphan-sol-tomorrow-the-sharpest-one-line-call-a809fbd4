"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence exact SOL/USD price call for tomorrow, plus the
single catalyst behind it, to <OUTPUT_DIR>/entry.txt.

Call (grounded 2026-12-10 ~15:07 WIB, live SOL ~$60.55-60.58):
  SOL is pinned just under the $62.83 pivot after $8.05M of shorts were
  liquidated in 24h while futures volume runs 6.36x spot. A push through
  the pivot forces the remaining shorts to cover, so tomorrow SOL takes
  out the pivot and closes the day at $62.90.
"""

import os

ENTRY = (
    "Tomorrow SOL reaches $62.90 as shorts cover into the $62.83 pivot "
    "after $8.05M of short liquidations, with futures volume running "
    "6.36x spot."
)


def main() -> None:
    # Gate self-check: 1-160 chars, one sentence (no ". " boundary inside),
    # exact price present. Decimal points inside numbers are not sentence ends.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate"
    assert ". " not in ENTRY and ENTRY.endswith("."), "entry must be one sentence"
    assert "$62.90" in ENTRY, "entry must carry the exact price call"
    assert "Tomorrow" in ENTRY, "entry must name the day"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
