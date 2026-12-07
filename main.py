"""Christmas Day Bitcoin Call entry.

Writes the best-reasoned BTC forecast (candidate A) to /output/entry.txt.
Stdlib only. No network, no clock, no files outside the repository.
"""

import os

ENTRY = (
    "Bitcoin trades $46,900 on 7 Dec, up from a $40,907 low on 5 Dec \u2014 "
    "its lowest since January 2024 \u2014 after sliding from ~$59,900. "
    "The trigger was real: AI-encryption fears plus record spot ETF "
    "redemptions: -$6.2B in November, then -$1.38B across 1\u20134 Dec, with "
    "-$715.6M on 3 Dec alone and BlackRock's IBIT -$1.13B month-to-date. "
    "Yet price rebounded ~15% in two days while Dec 4 still printed "
    "-$535.6M of outflows: sellers are exhausted. Post-halving issuance is "
    "3.125 BTC per block, and 24h volume near $47B shows buyers absorbing "
    "the tape. Thin Christmas liquidity favours drift, not a new leg down. "
    "Call: $52,000 on Christmas Day, range $48,000\u2013$56,000, confidence "
    "55%. Wrong if: ETF outflows exceed $500M on any single day after "
    "15 Dec, or BTC closes below $42,000."
)


def main():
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
