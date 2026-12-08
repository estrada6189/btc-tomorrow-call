#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC call for tomorrow to /output/entry.txt.

The call is a fixed, committed thesis grounded in the market as of
2026-12-08: BTC trading near $47,600 after a ~20% seven-day slide, with a
24h range of $45,877-$48,764. The single key catalyst is the institutional
backing for post-quantum signature research announced by BlackRock,
Fidelity, Coinbase and Strategy, which eases the security fears behind the
sell-off and pulls dip buyers back in. The invalidation is an exact,
checkable level: a close below the recent low of $45,877.
"""

CALL = (
    "Tomorrow BTC rallies toward $50,000 as BlackRock, Fidelity and Coinbase "
    "backing post-quantum signature research keeps easing security fears and "
    "pulls dip buyers back in. "
    "The call is dead if BTC closes below $45,877."
)


def main() -> None:
    import os

    # The house gate requires /output/entry.txt to be UTF-8 text of
    # 1 to 400 characters, not only white space.
    assert 1 <= len(CALL) <= 400, "call must be 1-400 characters"
    assert CALL.strip(), "call must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)
    print(f"({len(CALL.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
