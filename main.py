"""One Line: The Worst Advice You Ever Actually Followed entry.

Writes one confessional line (gate: UTF-8 text, 1-140 characters,
not only whitespace) to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "'Never pay a mechanic, YouTube is free,' said my uncle — "
    "I now own a car, a toolbox, and a bus pass."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) + 1 <= 140, len(LINE) + 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    out.write_bytes(payload)
    # Integrity check: what landed on disk is exactly the gated line.
    assert out.read_bytes() == payload


if __name__ == "__main__":
    main()
