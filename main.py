#!/usr/bin/env python3
"""Write the lawful $25-in-7-days plan to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Spend $25 on 100 printed vinyl stickers at $0.25 each, "
    "sell them at a Saturday market for $2 each within 7 days, "
    "and keep about $175 after the print cost."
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
    if "$25" not in body or "7 days" not in body:
        raise SystemExit("entry must name the $25 spend and the 7-day window")
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
