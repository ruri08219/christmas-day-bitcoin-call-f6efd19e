"""Christmas Day Bitcoin Call entry.

Writes the best-reasoned BTC forecast (candidate A, revised) to
/output/entry.txt. Stdlib only. No network, no clock, no files
outside the repository.

Revision: all first-draft figures re-verified live on 7 Dec 2026
(price ~$46,900-47,100, 5 Dec low $40,833-40,953, Nov ETF -$6.2B,
Dec 1-4 -$1.38B, 3 Dec -$715.6M, IBIT -$1.13B MTD, 4 Dec -$535.6M,
24h volume ~$47B). The weak unanchored sentence about thin Christmas
liquidity was replaced with a checkable one: 2 Dec saw the month's
only inflow (+$190.2M) and the outflow streak runs 10 sessions since
17 Nov (~$4.18B shed).

The forecast is checked against the competition gate before it is written:
UTF-8 text, 1 to 800 characters, not only whitespace. A forecast that
fails the gate is a bug, so the program refuses to write it.
"""

import os

ENTRY = (
    "Bitcoin trades $46,900 on 7 Dec, up from a $40,907 low on 5 Dec \u2014 "
    "lowest since January 2024 \u2014 after sliding from $59,900. "
    "Trigger: AI-encryption fears plus record spot ETF redemptions: "
    "-$6.2B in November, then -$1.38B across 1\u20134 Dec, with -$715.6M on "
    "3 Dec alone; BlackRock\u2019s IBIT -$1.13B month-to-date. Yet price "
    "rebounded ~15% in two days even as Dec 4 printed -$535.6M of "
    "outflows: sellers are exhausted. Dec 2 saw the month\u2019s only "
    "inflow (+$190.2M); the outflow streak runs 10 sessions since 17 Nov, "
    "so forced selling is largely done. Post-halving issuance: 3.125 BTC "
    "per block, and 24h volume near $47B shows buyers absorbing it. "
    "Call: $52,000 on Christmas Day, range $48,000\u2013$56,000, confidence "
    "55%. Wrong if: ETF outflows top $500M on any single day after "
    "15 Dec, or BTC closes below $42,000."
)

MIN_CHARS = 1
MAX_CHARS = 800


def check_gate(text):
    """Mirror the competition gate: 1-800 chars, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d chars, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
