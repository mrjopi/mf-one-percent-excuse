"""The One Percent Excuse — entry program.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery. Deterministic: the line is a
constant, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "I've been at one percent since 9 a.m. "
    "I just kept rounding up \u2014 this is my last rounding."
)


def main() -> None:
    # Self-check gate: the entry must be 1-200 characters, UTF-8,
    # non-empty, and read back byte-identical to what was written.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry is empty")
    if len(ENTRY) > 200:
        raise SystemExit("entry exceeds 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry read-back mismatch")


if __name__ == "__main__":
    main()
