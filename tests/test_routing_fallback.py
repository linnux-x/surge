"""Regression tests for routing-order fallback consistency."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "test_routing_order.py"
sys.path.insert(0, str(SCRIPT.parent))


def load_routing_module():
    spec = importlib.util.spec_from_file_location("routing_order", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FallbackOrderTests(unittest.TestCase):
    def test_teams_worldwide_media_uses_microsoft_only_on_its_udp_ports(self):
        module = load_routing_module()
        order = module.load_routing_order()
        rulesets = {path.name: module.load_ruleset(path) for path in module.RULE_DIR.glob("*.list")}

        for address in ("52.112.0.1", "52.122.0.1", "2603:1063::1"):
            with self.subTest(address=address):
                for port in range(3478, 3482):
                    self.assertEqual(
                        module.simulate_routing(address, order, rulesets, port=port, protocol="UDP"),
                        "Microsoft.list→Microsoft",
                    )
                for port, protocol in ((3477, "UDP"), (3482, "UDP"), (3478, "TCP")):
                    self.assertEqual(
                        module.simulate_routing(address, order, rulesets, port=port, protocol=protocol),
                        "FINAL→Global",
                    )

        self.assertEqual(
            module.simulate_routing("42.159.34.33", order, rulesets, port=3478, protocol="UDP"),
            "China_IP.list→DIRECT",
        )

    def test_fallback_order_matches_public_config(self):
        module = load_routing_module()
        parsed = module.load_routing_order()
        self.assertEqual(module.FALLBACK_ORDER, parsed)

    def test_binance_opt_in_routes_exchange_hosts_and_leaves_other_services_alone(self):
        module = load_routing_module()
        config = module.CONF_FILE.read_text(encoding="utf-8")
        optional_rule = "# RULE-SET,https://raw.githubusercontent.com/linnux-x/surge/main/Rule/Binance.list,Binance,extended-matching"
        self.assertEqual(config.count(optional_rule), 1)
        with TemporaryDirectory() as tmp:
            module.CONF_FILE = Path(tmp) / "Linnux.conf"
            module.CONF_FILE.write_text(config.replace(optional_rule, optional_rule.removeprefix("# ")),
                                        encoding="utf-8")
            order = module.load_routing_order()
        rulesets = {path.name: module.load_ruleset(path) for path in module.RULE_DIR.glob("*.list")}
        for hostname in ("www.binance.com", "accounts.binance.com", "api.binance.com",
                         "stream.binance.com", "ws-api.binance.com", "data-api.binance.vision",
                         "data-stream.binance.vision", "bin.bnbstatic.com", "public.bnbstatic.com",
                         "bpay.binanceapi.com"):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets), "Binance.list→Binance")
        for hostname, expected in (
            ("www.binance.us", "Global.list→Global"),
            ("api.binanceapi.com", "Global.list→Global"),
            ("www.bnbchain.org", "Global.list→Global"),
            ("other.bnbstatic.com", "FINAL→Global"),
            ("binance.com.example", "FINAL→Global"),
        ):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets), expected)

    def test_parser_excludes_rule_options_from_policy(self):
        module = load_routing_module()
        parsed = module.load_routing_order()
        self.assertEqual(("AdBlock.list", "REJECT"), parsed[0])  # pre-matching is an option, not a policy
        self.assertEqual(("WeChat.list", "WeChat"), parsed[1])
        self.assertEqual(("Speedtest_China.list", "DIRECT"), parsed[2])
        self.assertEqual(("Apple_AI.list", "Apple_AI"), parsed[4])
        self.assertEqual(("AppleMedia.list", "GlobalMedia"), parsed[5])
        self.assertEqual(("AI.list", "AI"), parsed[12])
        self.assertFalse(any(entry[1] in {"Gemini", "Claude"} for entry in parsed))

    def test_apns_aliases_and_device_ports(self):
        module = load_routing_module()
        path = module.RULE_DIR / "Custom" / "Apple_Push.list"
        push = module.load_ruleset(path)
        for host in ("api.push.apple.com", "init-p01st.push.apple.com", "init-s01st.push.apple.com",
                     "courier-push-apple.com.akadns.net", "push-apple.com.akadns.net",
                     "init-p01md-lb.push-apple.com.akadns.net", "init-p01st-lb.push-apple.com.akadns.net",
                     "init-s01st-lb.push-apple.com.akadns.net"):
            self.assertTrue(module.match_domain(host, push), host)
        for host in ("apple.com", "icloud.com", "other.akadns.net"):
            self.assertFalse(module.match_domain(host, push), host)
        networks = ("17.0.0.0/8", "2620:149:a44::/48", "2403:300:a42::/48",
                    "2403:300:a51::/48", "2a01:b740:a42::/48")
        expected = {"AND,((PROTOCOL,TCP),(DEST-PORT,5223),(IP-CIDR" +
                    ("6" if ":" in net else "") + "," + net + ",no-resolve))" for net in networks}
        self.assertEqual(expected, {line for line in path.read_text().splitlines()
                                    if line and not line.startswith(("#", "DOMAIN"))})

    def test_apple_rules_do_not_route_by_unscoped_request_metadata(self):
        module = load_routing_module()
        for name in ("Apple.list", "AppleMedia.list"):
            with self.subTest(ruleset=name):
                rules = module.load_ruleset(module.RULE_DIR / name)
                broad_rules = sorted(rule for rule in rules if rule.startswith((
                    "domain-keyword,", "user-agent,", "process-name,",
                )))
                self.assertEqual(broad_rules, [])

        global_media = module.load_ruleset(module.RULE_DIR / "GlobalMedia.list")
        broad_apple_tv_rules = {"user-agent,appletv*", "user-agent,com.apple.tv*", "process-name,tv"}
        self.assertEqual(broad_apple_tv_rules & global_media, set())

    def test_ai_keeps_claude_standalone_compatibility_without_the_gemini_redirect(self):
        module = load_routing_module()
        ai_rules = module.load_ruleset(module.RULE_DIR / "AI.list")
        for hostname in (
            "probe.livepreview.claude.app", "claude.site", "claude.new", "claude.dev",
            "www.claude.new", "claudeacademy.com", "www.claudeacademy.com", "claude.md",
        ):
            with self.subTest(hostname=hostname):
                self.assertTrue(module.match_domain(hostname, ai_rules))
        self.assertFalse(any(rule.startswith("url-regex,") and "continue=" in rule
                             for rule in ai_rules))

    def test_spotify_routes_to_global_media_without_the_dedicated_set(self):
        module = load_routing_module()
        order = [entry for entry in module.load_routing_order() if entry[0] != "Spotify.list"]
        rulesets = {path.name: module.load_ruleset(path) for path in module.RULE_DIR.glob("*.list")}
        for hostname in ("open.spotify.com", "api.spotify.com", "spotify.link", "audio-ak-spotify-com.akamaized.net"):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets),
                                 "GlobalMedia.list→GlobalMedia")

    def test_fast_uses_media_fallback_with_its_data_nodes(self):
        module = load_routing_module()
        order = [entry for entry in module.load_routing_order() if entry[0] != "Netflix.list"]
        rulesets = {path.name: module.load_ruleset(path) for path in module.RULE_DIR.glob("*.list")}
        for hostname in ("fast.com", "api.fast.com", "ipv4-c002-hkg003-pccw-isp.1.oca.nflxvideo.net"):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets),
                                 "GlobalMedia.list→GlobalMedia")

    def test_compiled_media_lists_omit_unscoped_client_patterns(self):
        module = load_routing_module()
        removed = {
            "TWMedia.list": {"user-agent,anime*"},
            "USMedia.list": {"user-agent,tver-release*", "user-agent,hulu*"},
            "GlobalMedia.list": {"user-agent,anime*", "user-agent,tver-release*",
                                 "user-agent,line*", "user-agent,max*"},
            "Global.list": {"user-agent,anime*", "domain-keyword,whatsapp", "domain-keyword,spotify"},
        }
        for name, patterns in removed.items():
            with self.subTest(name=name):
                self.assertFalse(patterns & module.load_ruleset(module.RULE_DIR / name))

    def test_general_sites_stay_out_of_media_fallback(self):
        module = load_routing_module()
        dedicated = {"Disney.list", "Netflix.list", "Spotify.list"}
        order = [entry for entry in module.load_routing_order() if entry[0] not in dedicated]
        rulesets = {path.name: module.load_ruleset(path) for path in module.RULE_DIR.glob("*.list")}
        for hostname in ("feeds.ir.netflix.net", "abcnews.go.com", "disneystore.com", "35.186.224.47"):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets), "Global.list→Global")
        for hostname in ("netflix.net", "my.disney.com", "registerdisney.go.com", "hotstar.com"):
            with self.subTest(hostname=hostname):
                self.assertEqual(module.simulate_routing(hostname, order, rulesets), "GlobalMedia.list→GlobalMedia")


if __name__ == "__main__":
    unittest.main()
