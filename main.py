"""Emit the Solana daily-research formula entry as a single text file.

The entry is one plain-text block (587 characters) describing a
four-stage daily routine: ingest market data, score it, alert on
signals, and fall back safely when a feed breaks.
"""

ENTRY_TEXT = "Solana Daily Research Formula, 06:00 UTC cron. 1 INGEST: Helius (flows, DEX trades), Jupiter Price v3 (SOL + top-20), DefiLlama (TVL), Birdeye/DexScreener (volume, new pairs). 2 SCORE 06:05: rank by 24h volume vs 7d median, TVL change, whale >$100k; GLM-4.6 scans X/Discord; score=.4 momentum+.3 flows+.3 sentiment. 3 ALERT: Telegram if score>=70, SOL +/-5%/1h, volume >=3x median; Discord if TVL +/-10%/24h; 4h cooldown/token+signal, dedupe, 18:00 digest. 4 FAILSAFE: Helius 429 -> backoff 60s x3, fallback RPC; missing feed -> last-good flagged STALE; $2/day cap; 3 fails page on-call."

OUTPUT_PATH = "/output/entry.txt"

# Entry text is fixed by the brief; only the plumbing below may change.


def validate(text):
    """Check the entry text is acceptable before it is written out."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    text.encode("utf-8")
    if not 1 <= len(text) <= 600:
        raise ValueError("entry must be between 1 and 600 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def verify_written(path, expected):
    """Read the file back and confirm it matches the expected text."""
    with open(path, "r", encoding="utf-8") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError("written file does not match the entry text")
    return True


def main():
    validate(ENTRY_TEXT)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    verify_written(OUTPUT_PATH, ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
