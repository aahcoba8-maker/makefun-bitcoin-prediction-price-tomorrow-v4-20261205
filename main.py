#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow -- v4 entry.

Derivation (own analysis, from fresh Binance US data fetched in this
session on 5 Dec 2026 ~05:40 WIB):

The 3 December flush ran $59,640.77 down to $50,854.82. The bounce died
the next day: 4 December printed a high of only $53,627.80, then a
SECOND flush leg drove price to a new low of $47,500.00 on 766 BTC of
volume -- nearly the 825 BTC of flush day one, so sellers are still
heavy, not exhausted. The broken $50,854.82 low is now resistance.

The 6 December close stalls at the 38.2% retracement of that second
leg: $47,500.00 + 0.382 x ($53,627.80 - $47,500.00) = $49,840.82,
rounded to $49,841 -- under $50,000 and under the broken shelf, so
the bounce fails before it can retest the old low. A daily close
above $50,855 voids the call.

Deterministic, stdlib-only, no network. Writes the entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise /output/entry.txt.
"""

import os

# --- Fresh market data (Binance US public API, 5 Dec 2026 ~05:40 WIB) ---
# Daily candles, UTC. The 4 Dec candle was still printing at fetch time
# (it closes 07:00 WIB 5 Dec); its high and low were already set.
CANDLE_DEC3 = {"open": 58934.83, "high": 59640.77, "low": 50854.82,
                "close": 52857.92, "volume_btc": 825.10}
CANDLE_DEC4 = {"open": 52853.31, "high": 53627.80, "low": 47500.00,
                "close": 47934.77, "volume_btc": 766.12}
TICKER_24H = {"last": 47924.63, "open": 54041.95, "high": 54043.18,
              "low": 47500.00, "change_pct": -11.32, "vwap": 50695.40,
              "volume_btc": 822.01}

RETRACE = 0.382           # Fibonacci retracement of the second flush leg
TARGET_DATE = "6 December"


def derive_target():
    """Return (target, leg_drop, leg_high, leg_low) in whole dollars.

    Second flush leg: 4 Dec high -> 4 Dec low. Target = low + 38.2%
    of that leg.
    """
    leg_high = CANDLE_DEC4["high"]
    leg_low = CANDLE_DEC4["low"]
    leg_drop = leg_high - leg_low
    target = leg_low + RETRACE * leg_drop
    return (round(target), round(leg_drop),
            round(leg_high), round(leg_low))


def invalidation_level():
    """Broken 3 Dec low, now resistance; a daily close above it voids."""
    return round(CANDLE_DEC3["low"])


def build_entry():
    """Compose the single entry text from the derived numbers."""
    target, leg_drop, leg_high, leg_low = derive_target()
    invalid = invalidation_level()
    volume = round(CANDLE_DEC4["volume_btc"])
    text = (
        f"Bitcoin closes {TARGET_DATE} at ${target:,}. "
        f"The second flush leg ran ${leg_high:,} to ${leg_low:,} "
        f"on {volume} BTC; the 38.2% retracement of that "
        f"${leg_drop:,} drop is ${target:,}, capped by the broken "
        f"${invalid:,} low, now resistance. "
        f"A daily close above ${invalid:,} voids the call."
    )
    return text


def main():
    """Write the entry text, enforcing the kit scorer gate."""
    text = build_entry()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(encoded)
    print(f"wrote {path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
