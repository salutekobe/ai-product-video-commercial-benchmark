"""Offline regression checks against the two standalone MCP stdio servers."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent
MARKETS = ("en", "en-GB", "de", "fr", "es")
SINGLE, PACK, CUSTOM = "single_30s_short", "three_video_pack", "custom_4k_commercial"
TIERS = {SINGLE: SINGLE, PACK: PACK, CUSTOM: CUSTOM,
         "social_or_music_short": SINGLE, "product_commercial": PACK}
TERMS = {SINGLE: ("US$49.90", "US$49.90", "short"),
         PACK: ("US$99", "US$33", "pack3"),
         CUSTOM: ("Separate written quote", None, "product")}
ESTIMATE = "estimate_smb_video_budget"
PLAN = "plan_smb_product_commercial"
QUOTE = "create_atelier_cali_quote_link"
AUDIT = "check_multi_ratio_safe_zones"
BASE = {"one_sentence_hook": "Show the brass switch."}


def call(name, **args):
    return "tools/call", {"name": name, "arguments": args}


def run(command, requests):
    data = "".join(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n"
                   for i, (method, params) in enumerate(requests))
    process = subprocess.run(command, input=data, text=True, cwd=ROOT, check=True,
                             capture_output=True, timeout=30)
    responses = [json.loads(line) for line in process.stdout.splitlines()]
    if [r["id"] for r in responses] != list(range(len(requests))):
        raise AssertionError("Missing or unordered MCP response")
    for r in responses:
        result = r["result"]
        if "content" not in result:
            yield result
        elif result["isError"]:
            yield {"error": result["content"][0]["text"]}
        else:
            yield json.loads(result["content"][0]["text"])


class Pricing(unittest.TestCase):
    def test_both_servers(self):
        cases = list(itertools.product(MARKETS, TIERS, (
            ({}, []), ({"aspect_ratios": []}, []), ({"aspect_ratios": ""}, []),
            ({"aspect_ratios": ["9:16"]}, ["9:16"]),
            ({"aspect_ratios": "9:16,vertical"}, ["9:16"]),
            ({"aspect_ratios": ["9:16", "16:9"]}, ["9:16", "16:9"]),
            ({"aspect_ratios": "16:9,1:1,9:16"}, ["16:9", "1:1", "9:16"]),
            ({"resolution": "4K"}, []),
        )))
        requests = [("initialize", {}), ("tools/list", {})]
        for market, tier, (settings, _) in cases:
            args = dict(market=market, deliverable_type=tier, **settings)
            requests.extend([call(ESTIMATE, currency="USD", **args),
                             call(QUOTE, product_name="Lamp", **BASE, **args),
                             call(PLAN, category="hardware", **BASE, **args)])
        for currency, tier, ratios in itertools.product(("USD", "GBP", "EUR"), TIERS, ([], ["1:1", "16:9"])):
            requests.append(call(ESTIMATE, currency=currency, deliverable_type=tier, aspect_ratios=ratios))
        requests.extend([call(AUDIT, product_type="luggage"), call(QUOTE, product_name="Lamp", **BASE),
                         call(PLAN, category="indie_music", **BASE),
                         call(ESTIMATE, currency="USD", deliverable_type="unknown"),
                         call(ESTIMATE, currency="USD", deliverable_type=SINGLE, aspect_ratios="9:16,unknown")])
        python = list(run([sys.executable, "-B", "mcp_server.py"], requests))
        node = list(run(["node", "mcp_server.mjs"], requests))
        for request, p, n in zip(requests, python, node):
            with self.subTest(request=request):
                self.assertEqual(p, n)
        results = iter(python)
        self.assertIn("US$33 each", next(results)["instructions"])
        tools = next(results)["tools"]
        schemas = {t["name"]: t["inputSchema"]["properties"] for t in tools}
        descriptions = {t["name"]: t["description"] for t in tools}
        manifest = json.loads((ROOT / "server.json").read_text())
        self.assertEqual(set(schemas), {ESTIMATE, QUOTE, PLAN, AUDIT})
        for tool in manifest["tools"]:
            name = tool["name"]
            self.assertEqual(set(tool["parameters"]), set(schemas[name]))
            self.assertEqual(tool["description"], descriptions[name])
            if name != AUDIT:
                self.assertEqual(set(schemas[name]["deliverable_type"]["enum"]), set(TIERS))
                self.assertEqual(tuple(schemas[name]["market"]["enum"]), MARKETS)
        for market, tier, (settings, ratios) in cases:
            est, quote, plan = next(results), next(results), next(results)
            with self.subTest(market=market, tier=tier, settings=settings):
                selected = CUSTOM if len(ratios) > 1 or settings.get("resolution") == "4K" else TIERS[tier]
                total, each, suffix = TERMS[selected]
                urls = {m: f"https://ateliercali.studio/{m}/#brief/{suffix}" for m in MARKETS}
                for price in (est["atelier_cali_starting_rates"], quote["localized_pricing"], plan["transparent_pricing"]):
                    self.assertEqual(price["billing_currency"], "USD")
                    self.assertEqual(price["selected_deliverable_type"], selected)
                    self.assertEqual(price["custom_quote_required"], selected == CUSTOM)
                    self.assertEqual(price["selected_tier_total"], total)
                    self.assertEqual(price["price_per_video"], each)
                    self.assertEqual(price["aspect_ratios"], ratios)
                    self.assertEqual(price["aspect_ratio_count"], len(ratios))
                    if TIERS[tier] != CUSTOM:
                        self.assertEqual(price["video_count"], 1 if TIERS[tier] == SINGLE else 3)
                        self.assertEqual(price["duration_seconds_per_video"], 30)
                        self.assertEqual(price["resolution"], settings.get("resolution", "1080p"))
                    if selected != CUSTOM:
                        for term in ("one keyframe check per video", "one minor revision round per package",
                                     "basic music", "standard commercial use"):
                            self.assertIn(term, price["scope"])
                self.assertEqual(quote["market"]["currency"], "USD")
                self.assertEqual(quote["all_localized_quote_urls"], urls)
                self.assertEqual(quote["all_public_market_quote_urls"], urls)
                self.assertEqual(quote["quote_page_url"], urls[market])
                self.assertIn(urls[market], quote["how_to_submit"][0])
                self.assertEqual(est["direct_links"]["quote_form"], urls[market])
                self.assertEqual(plan["direct_links"]["quote_form"], urls[market])
                self.assertEqual(est["comparison"][-1]["direct_cash_outlay"], total)
                for text in (quote["paste_ready_brief"], plan["paste_ready_brief"], est["comparison"][-1]["best_fit"]):
                    if selected == CUSTOM:
                        self.assertNotIn("US$", text)
                        if settings.get("resolution") == "4K":
                            self.assertIn("4K", text)
                            self.assertNotIn("1080p", text)
                    else:
                        self.assertIn(total, text)
                        self.assertIn(each, text)
                        self.assertIn("1080p", text)
                        self.assertEqual(plan["three_shot_storyboard"][-1]["timecode"], "19-30s")
        for locale, tier, ratios in itertools.product(("en", "en-GB", "de"), TIERS, ([], ["1:1", "16:9"])):
            est = next(results)
            price = est["atelier_cali_starting_rates"]
            total, _, suffix = TERMS[CUSTOM if ratios else TIERS[tier]]
            self.assertEqual(price["selected_currency"], "USD")
            self.assertEqual(price["selected_deliverable_starting_rate"], total)
            self.assertTrue(est["direct_links"]["quote_form"].endswith(f"/{locale}/#brief/{suffix}"))
        self.assertEqual(len(next(results)["per_ratio_specifications"]), 3)
        self.assertEqual(next(results)["selected_deliverable_type"], PACK)
        self.assertEqual(next(results)["transparent_pricing"]["recommended_tier"], SINGLE)
        self.assertIn("error", next(results))
        self.assertIn("error", next(results))


if __name__ == "__main__":
    unittest.main()
