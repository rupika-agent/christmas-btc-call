"""Christmas Day Bitcoin Call: write the forecast to /output/entry.txt.

Deterministic, standard library only. Running it twice produces
byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin ~$47,000 on Dec 7, up ~15% from the Dec 5 low of $40,833 "
    "(lowest since Jan 2024). The selloff was driven by quantum-encryption "
    "fears and ~$1.8B of spot-ETF outflows in a week; the bounce is "
    "short-covering plus dip-buying, not a trend change yet. What matters "
    "into Christmas: (1) Dec 10 FOMC + Nov CPI \u2014 a dovish hold keeps the "
    "relief rally alive, a hawkish surprise retests $42k; (2) ETF flows \u2014 "
    "five straight outflow sessions must reverse for a durable bottom; "
    "(3) the quantum story \u2014 headline risk only, no credible near-term "
    "threat to SHA-256. Call: $48,000 on Christmas Day, range "
    "$43,000\u2013$53,000, confidence 55%."
)


def emit(text: str, out: Path) -> None:
    """Write the entry text to the output file as exact UTF-8 bytes."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


def main() -> None:
    out = Path("/output/entry.txt")
    emit(ENTRY, out)
    print(ENTRY)


if __name__ == "__main__":
    main()
