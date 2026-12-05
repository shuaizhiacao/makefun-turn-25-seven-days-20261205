#!/usr/bin/env python3
"""Write the lawful $25-in-7-days plan to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Day 1: spend $25 on 50 vinyl laptop stickers at $0.50 each. "
    "Days 2-6: sell them for $2 each at a Saturday market and campus boards. "
    "By day 7 that is $100 sold, $75 after the print cost."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    body = text.strip()
    if not 1 <= len(body) <= 240:
        raise SystemExit(f"entry length {len(body)} out of range")
    if "\n" in body:
        raise SystemExit("entry must be one line")
    lowered = body.lower()
    for banned in ("gambl", "crypto", "bitcoin", "lottery"):
        if banned in lowered:
            raise SystemExit(f"banned topic: {banned}")
    if "$25" not in body or "day 7" not in body.lower():
        raise SystemExit("entry must name the $25 spend and the 7-day window")
    if "sticker" not in lowered or "$2" not in body or "$0.50" not in body:
        raise SystemExit("entry must name the product, unit cost, and sell price")
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
