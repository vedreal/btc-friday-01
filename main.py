"""Bitcoin Next Friday: One Number, One Reason - make.fun entry.

Writes one line (135 chars, gate is 1-160) to /output/entry.txt:
a single exact BTC USD price for Friday, Dec. 18, 2026, with the
single concrete reason behind it (U.S. spot ETF flow reversal).
"""

import os

ENTRY = (
    "BTC on Friday, Dec. 18: $49,650, because U.S. spot ETFs took in "
    "$571M last week, ending six weeks of outflows and bringing buyers back."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except PermissionError:  # local run outside the harness sandbox
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"{len(ENTRY)} chars -> {out_path}: {ENTRY}")


if __name__ == "__main__":
    main()
