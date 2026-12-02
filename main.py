"""Entry for make.fun bounty "Apakah semua air sama?".

Writes one line of Indonesian comedy to $MAKEFUN_OUTPUT_DIR/entry.txt:
whether all water is the same, and why.
"""

import os

ENTRY = (
    "Tidak: air hujan jatuh dari langit gratis, "
    "air mineral jatuh dari rak Rp5.000 "
    "\u2014 Tuhan memberi, minimarket menagih."
)


def main() -> None:
    # Gate mirror: the sealed scorer requires 1-140 characters, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
