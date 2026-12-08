"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

One sentence of advice for someone starting over: plain words, three
small acts a person can actually do today, and the insight that
momentum — not a grand plan — carries a fresh start forward.

Prints the line to stdout and writes the same line to entry.txt inside
MAKEFUN_OUTPUT_DIR (or /output as fallback), the artifact the make.fun
program/v1 harness grades. The gate requires 1 to 120 characters, so
the line is kept inside that limit. Std-lib only, deterministic: no
network, no clock, no randomness — the same line every run.
"""

import os

LINE = "Start small on purpose: one honest phone call, one tidy corner, one promise kept, and momentum does the rest."


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
