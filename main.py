#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — writes one committed BTC call.

Stdlib only. Writes two sentences (1-400 chars) to /output/entry.txt.
Grounded in the live BTC price at build time: ~$47,420 on 2026-12-08
(CoinGecko $47,420, Coinbase $47,426.48), up ~2.25% in 24h as BTC
recovers from the December 5 flush below $46,000. Tomorrow, December 9,
the FOMC announces its rate decision at 2:00 p.m. ET with a new Summary
of Economic Projections (dot plot).
"""

from pathlib import Path

ENTRY = (
    "Tomorrow BTC pushes to $49,000 as the FOMC decision at 2:00 p.m. ET "
    "holds rates and the new dot plot pulls rate-cut expectations forward, "
    "repricing risk appetite higher into the close. "
    "The call is dead on a daily close below $46,500."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
