#!/usr/bin/env python3
"""A one-line forecast for the 2027 economic crisis.

The scene is domestic rather than abstract: rent, the most ordinary
monthly bill, stops being paid in money at all. Instant noodles are
the emergency currency, and the landlord's one condition — spicy
only — is the detail that makes the collapse feel lived-in. Cash has
not merely lost value; it has lost its flavour.
"""

import os
from pathlib import Path

FORECAST = (
    "In 2027 my landlord will accept rent in instant noodles, "
    "but only the spicy ones, because cash has lost its flavour."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(FORECAST) <= 140
    assert FORECAST.strip() and "\n" not in FORECAST
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORECAST + "\n", encoding="utf-8")
    print(FORECAST)


if __name__ == "__main__":
    main()
