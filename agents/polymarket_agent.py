import requests
from collections import defaultdict

def get_polymarket_traders():
    try:
        # ---------- STEP 1: Fetch trades (for scoring) ----------
        trades_url = "https://clob.polymarket.com/trades"
        trades_res = requests.get(trades_url)
        trades_data = trades_res.json()

        wallet_stats = defaultdict(lambda: {"volume": 0, "trades": 0})

        for trade in trades_data[:200]:
            wallet = trade.get("taker", "unknown")
            size = float(trade.get("size", 0))

            wallet_stats[wallet]["volume"] += size
            wallet_stats[wallet]["trades"] += 1

        # ---------- STEP 2: Fetch market metadata (for niche) ----------
        gamma_url = "https://gamma-api.polymarket.com/markets"
        gamma_res = requests.get(gamma_url)
        gamma_data = gamma_res.json()

        niches = []
        for market in gamma_data[:20]:
            if market.get("category"):
                niches.append(market.get("category"))

        # fallback niche
        default_niche = niches[0] if niches else "Polymarket"

        # ---------- STEP 3: Build traders ----------
        traders = []

        for wallet, stats in wallet_stats.items():
            score = stats["volume"] * stats["trades"]
            # score = (stats["volume"] * 0.7) + (stats["trades"] * 0.3)

            traders.append({
                "wallet": wallet,
                "score": score,
                "niche": default_niche
            })

        # ---------- STEP 4: Sort ----------
        traders = sorted(traders, key=lambda x: x["score"], reverse=True)

        return traders[:5]

    except Exception as e:
        return [{"error": str(e)}]



# import requests
# from collections import defaultdict
#
# POLYMARKET_API = "https://clob.polymarket.com/trades"
#
# def get_polymarket_traders():
#     try:
#         res = requests.get(POLYMARKET_API)
#         data = res.json()
#
#         wallet_stats = defaultdict(lambda: {"volume": 0, "trades": 0})
#
#         for trade in data[:200]:  # limit for speed
#             wallet = trade.get("taker", "unknown")
#             size = float(trade.get("size", 0))
#
#             wallet_stats[wallet]["volume"] += size
#             wallet_stats[wallet]["trades"] += 1
#
#         traders = []
#         for wallet, stats in wallet_stats.items():
#             score = stats["volume"] * stats["trades"]  # simple consistency score
#             traders.append({
#                 "wallet": wallet,
#                 "score": score,
#                 "niche": "Polymarket"
#             })
#
#         # sort top traders
#         traders = sorted(traders, key=lambda x: x["score"], reverse=True)
#
#         return traders[:5]
#
#     except Exception as e:
#         return [{"error": str(e)}]

# def get_polymarket_traders():
#     return [
#         {"wallet": "0xAAA", "profit": 1200, "niche": "Politics"},
#         {"wallet": "0xBBB", "profit": 900, "niche": "NBA"}
#     ]