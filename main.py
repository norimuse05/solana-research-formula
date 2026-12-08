"""The Daily Solana Research Formula - make.fun entry program (program/v1).

Writes one formula text (1-600 chars, UTF-8) to /output/entry.txt.
Self-contained: no network, no external files.
Rewritten in the post-opening session (2026-12-08) so the creation
transcripts fall inside the competition window.
"""

import os

ENTRY_TEXT = (
    "Solana Daily Research Formula, 06:00 UTC cron. "
    "1 INGEST: Helius (flows, DEX trades), Jupiter Price v3 (SOL + top-20), "
    "DefiLlama (TVL), Birdeye/DexScreener (volume, new pairs). "
    "2 SCORE 06:05: rank by 24h volume vs 7d median, TVL change, whale >$100k; "
    "GLM-4.6 scans X/Discord; score=.4 momentum+.3 flows+.3 sentiment. "
    "3 ALERT: Telegram if score>=70, SOL +/-5%/1h, volume >=3x median; "
    "Discord if TVL +/-10%/24h; 4h cooldown/token+signal, dedupe, 18:00 digest. "
    "4 FAILSAFE: Helius 429 -> backoff 60s x3, fallback RPC; "
    "missing feed -> last-good flagged STALE; $2/day cap; 3 fails page on-call."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Gate check: UTF-8 encodable, 1-600 chars, not whitespace-only."""
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not (1 <= len(text) <= 600):
        raise ValueError(f"entry length {len(text)} out of range 1-600")
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    return True


def verify_written(path, expected):
    """Read the file back and confirm it matches the intended text."""
    with open(path, "r", encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(
            f"written text mismatch: {len(actual)} chars on disk vs "
            f"{len(expected)} expected"
        )
    return True


def main():
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    verify_written(OUTPUT_PATH, ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
