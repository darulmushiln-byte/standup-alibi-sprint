#!/usr/bin/env python3
"""Standup Alibi Sprint — one excuse for missing the morning standup.

Writes a single fixed sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: no clock,
no randomness, no network, no model calls.
"""
import os

LINE = (
    "Sorry I missed standup; I joined the wrong one downstairs, "
    "gave my full update, and only realized when they assigned me a buddy "
    "for their office move."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
