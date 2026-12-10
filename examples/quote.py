#!/usr/bin/env python3
"""Find a prediction market and compare what $X buys on Polymarket vs Hyperliquid HIP-4.

No API key needed. Standard library only.

    python3 quote.py "premier league" 100
"""
import json
import sys
import urllib.parse
import urllib.request

API = "https://www.slay.money/api"


def get(path: str, **params) -> dict:
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "slay-predict-agent-kit/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main() -> None:
    words = sys.argv[1] if len(sys.argv) > 1 else "premier league"
    usd = float(sys.argv[2]) if len(sys.argv) > 2 else 100

    markets = get("/data/markets", q=words, venue="both").get("markets", [])
    if not markets:
        sys.exit(f"No live market listed on both venues matches {words!r}")
    m = markets[0]
    print(f"{m['title']}  ({m['url']})")
    print(f"Option: {m['options'][0]['label']}, buying Yes for ${usd:,.2f}\n")

    q = get("/trade/quote", market=m["id"], option=0, outcome="yes", side="buy", usd=usd)
    for venue, v in q.get("quotes", {}).items():
        if v.get("error"):
            print(f"{venue:12} no book right now ({v['error']})")
            continue
        print(f"{venue:12} {v['shares']:>9.2f} shares  avg {v['avgPrice'] * 100:5.1f}¢  fee ${v['feeUsd']:.2f}  full fill: {v['full']}")
    print(f"\nBetter fill: {q.get('best') or 'no venue can fill this'}")


if __name__ == "__main__":
    main()
