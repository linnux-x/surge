import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import audit_rules  # noqa: E402
import policy  # noqa: E402
import rule_validator  # noqa: E402
import test_routing_order  # noqa: E402
import validate_override_manifest  # noqa: E402


class KeywordPolicyTests(unittest.TestCase):
    def test_single_source_of_truth(self):
        self.assertIs(rule_validator.RISKY_DOMAIN_KEYWORDS, policy.RISKY_DOMAIN_KEYWORDS)
        self.assertFalse(hasattr(validate_override_manifest, "RISKY_DOMAIN_KEYWORDS"))

    def test_brand_generic_and_short_keywords_are_risky(self):
        for keyword in ("apple", "Google", "siri", "gmail", "1drv", "qiyi", "avtb", "x"):
            self.assertTrue(policy.is_risky_domain_keyword(keyword), keyword)

    def test_reviewed_short_and_specific_keywords_pass(self):
        for keyword in ("porn", "youtube", "telegram", "epicgames"):
            self.assertFalse(policy.is_risky_domain_keyword(keyword), keyword)

    def test_validator_warns_on_short_keyword(self):
        warnings = rule_validator.warn_rule_file(["DOMAIN-KEYWORD,siri"], "Apple_AI.list")
        self.assertEqual(len(warnings), 1)
        self.assertEqual(rule_validator.warn_rule_file(["DOMAIN-KEYWORD,youtube"], "YouTube.list"), [])

    def test_opaque_cdn_and_hex_boundaries(self):
        self.assertTrue(rule_validator.validate_rule_file(["DOMAIN-SUFFIX,12345.cloudfront.net"], "AI.list"))
        self.assertTrue(rule_validator.validate_rule_file(["DOMAIN,deadbeef.cloudfront.net"], "AI.list"))
        self.assertEqual(
            rule_validator.validate_rule_file(
                ["DOMAIN-SUFFIX,cl2.apple.com.edgekey.net.globalredir.akadns.net"],
                "Apple_CN.list",
            ),
            [],
        )
        self.assertEqual(rule_validator.validate_rule_file(["DOMAIN,cafe.cloudfront.net"], "AI.list"), [])
        self.assertEqual(rule_validator.validate_rule_file(["DOMAIN-SUFFIX,facade.auth0.com"], "AI.list"), [])

    def test_url_regex_with_quantifier_comma_validates_and_matches(self):
        rule = r"URL-REGEX,^https://example\.test/items/[0-9]{1,3}$"
        self.assertEqual(rule_validator.validate_rule_file([rule], "Download.list"), [])
        self.assertTrue(
            test_routing_order.match_domain(
                "example.test", {rule}, url="https://example.test/items/12"
            )
        )
        self.assertFalse(
            test_routing_order.match_domain(
                "example.test", {rule}, url="https://example.test/items/1234"
            )
        )

    def test_adblock_allows_ad_delivery_but_flags_attribution(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "AdBlock.list").write_text(
                "DOMAIN-SUFFIX,doubleclick.net\n"
                "DOMAIN-SUFFIX,googlesyndication.com\n"
                "DOMAIN-SUFFIX,adjust.com\n",
                encoding="utf-8",
            )
            with patch.object(audit_rules, "RULE_DIR", root):
                findings = audit_rules.check_new_shared_infrastructure()
            self.assertEqual(len(findings), 1)
            self.assertIn("adjust.com", findings[0]["rule"])


if __name__ == "__main__":
    unittest.main()
