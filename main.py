"""The Daily Solana Research Formula -- make.fun entry.

Writes the one-line daily research formula to /output/entry.txt.
Stdlib only; deterministic: the same text on every run.
"""

import os

TEXT = (
    "DAILY SOLANA RESEARCH LOOP, 07:00 UTC cron: 1) INGEST Helius webhooks "
    "(new pairs, whales), Birdeye price/vol, Jupiter quotes, DexScreener "
    "trending, X lists. 2) FILTER liquidity\u2265$50k, 24h vol\u2265$200k, holders\u2265"
    "500, RugCheck+honeypot pass. 3) SCORE Claude scores narrative/momentum/"
    "risk 1\u20135 with reasons. 4) ALERT score\u22654\u2192Telegram #sol-alerts: entry, "
    "invalidation, size\u22642% NAV; else log. 5) DEDUP 24h cooldown/token, max "
    "5/day, 18:00 UTC digest. 6) GUARD 429\u2192backoff 60s\u00d73, missing feed\u2192"
    "skip+log, $2/day cap, 3 fails\u2192page on-call, halt. 7) REVIEW log "
    "outcomes, weekly win-rate check, retune thresholds."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Self-check the gate: UTF-8, 1-600 chars, one line, not only whitespace.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt differs from TEXT"
    assert 1 <= len(written) <= 600, "gate: 1-600 characters, got %d" % len(written)
    assert written.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in written, "gate: entry must be a single line"


if __name__ == "__main__":
    main()
