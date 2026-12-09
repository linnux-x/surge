import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_surge_repo as repo


class SurgeFormatTests(unittest.TestCase):
    def test_current_public_profile_and_modules_pass(self):
        errors: list[str] = []
        repo.check_profile_and_module_formatting(errors)
        self.assertEqual(errors, [])

    def test_rejects_module_header_spaces_and_numeric_requires_body(self):
        bad_module = (
            "#!name = Demo\n"
            "\n"
            "[Script]\n"
            "demo=type=http-response,pattern=^https://example\\.com/\\d{1,3}$,requires-body=1,script-path=a.js\n"
        )
        errors = repo.validate_surge_format_text(bad_module, is_module=True, label="Module/Demo.sgmodule")
        self.assertTrue(any("spaces around '='" in e for e in errors))
        self.assertTrue(any("top-level assignment" in e for e in errors))
        self.assertTrue(any("expected ', '" in e for e in errors))
        self.assertTrue(any("requires-body" in e for e in errors))

    def test_allows_regex_quantifier_commas_in_pattern(self):
        good_module = (
            "#!name=Demo\n"
            "\n"
            "[Script]\n"
            "demo = type=http-response, pattern=^https://example\\.com/\\d{1,3}$, requires-body=true, script-path=a.js\n"
        )
        self.assertEqual(repo.validate_surge_format_text(good_module, is_module=True, label="Module/Demo.sgmodule"), [])

    def test_rejects_unquoted_spaced_group_and_extra_blank_lines(self):
        bad_conf = (
            "[Proxy Group]\n"
            "HK = smart, include-other-group=My Nodes, icon-url=https://example.test/i.png\n"
            "\n"
            "\n"
            "[Rule]\n"
            "\n"
            "FINAL,DIRECT\n"
        )
        errors = repo.validate_surge_format_text(bad_conf, is_module=False, label="Conf/Linnux.conf")
        self.assertTrue(any("include-other-group" in e for e in errors))
        self.assertTrue(any("consecutive blank lines" in e for e in errors))
        self.assertTrue(any("blank line immediately after [Rule]" in e for e in errors))
