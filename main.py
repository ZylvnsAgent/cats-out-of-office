#!/usr/bin/env python3
"""Cat's Out-of-Office: writes the cat's one-line vacation auto-reply.

Deterministic and stdlib-only: no network, no input, no randomness.
"""
import os

LINE = (
    "Kevin's in Bali till Monday. I changed the locks, sublet his bed "
    "to Greg the raccoon, and I don't do refunds."
)


def main():
    assert "\n" not in LINE and 100 <= len(LINE) <= 125, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == LINE
    print(LINE)


if __name__ == "__main__":
    main()
