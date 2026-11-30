"""Failure cases must preserve rule semantics and the last valid file."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import generate_rules as generator


class GenerationSafetyTests(unittest.TestCase):
    def test_cidr_with_different_options_is_retained(self):
        for kind, parent, child in [('IP-CIDR', '203.0.113.0/24', '203.0.113.0/25'),
                                    ('IP-CIDR6', '2001:db8::/32', '2001:db8:1::/48')]:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as d:
                p = Path(d) / 'rules.list'
                original = f'{kind},{parent},no-resolve\n{kind},{child}\n'
                p.write_text(original)
                generator.prune_redundant_cidr(p)
                self.assertEqual(p.read_text(), original)

    def test_same_option_cidr_still_pruned(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'rules.list'
            p.write_text('IP-CIDR,203.0.113.0/24,no-resolve\nIP-CIDR,203.0.113.0/25,no-resolve\n')
            generator.prune_redundant_cidr(p)
            self.assertEqual(p.read_text(), 'IP-CIDR,203.0.113.0/24,no-resolve\n')

    def run_invalid_source(self, lines, exception):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            target = root / 'Test.list'
            original = '# known valid\nDOMAIN,previous.example\n'
            target.write_text(original)
            with patch.object(generator, 'RULE_DIR', root), patch.object(generator, 'MANUAL_DIR', root / 'Manual'), patch.object(generator, 'fetch_source', return_value=lines):
                with self.assertRaises(exception):
                    generator.process_rule('Test.list', 'Test', [('Test upstream', 'https://example.test/rules', None)])
            self.assertEqual(target.read_text(), original)
            self.assertEqual(list(root.glob('*.tmp')), [])

    def test_empty_upstream_aborts_without_replacing_valid_output(self):
        self.run_invalid_source(['# empty upstream'], ValueError)

    def test_invalid_rules_do_not_overwrite_valid_output(self):
        self.run_invalid_source(['NOT-A-RULE,example.test'], generator.RuleValidationError)

    def test_validator_preserves_option_distinction(self):
        from rule_validator import validate_rule_file
        rules = ['IP-CIDR,203.0.113.0/24,no-resolve', 'IP-CIDR,203.0.113.0/25']
        self.assertFalse(any('redundant CIDR' in e for e in validate_rule_file(rules, 'Test.list')))
        self.assertTrue(any('redundant CIDR' in e for e in validate_rule_file([rules[0], rules[1]+',no-resolve'], 'Test.list')))

    def test_exact_domain_port_rule_requires_valid_port_and_no_policy(self):
        from rule_validator import validate_rule_file
        rule = 'AND,((DOMAIN,test.example),(DEST-PORT,8080))'
        self.assertEqual(validate_rule_file([rule], 'Speedtest.list'), [])
        for invalid in (rule.replace('8080', '0'), rule.replace('8080', '65536'), rule + ',DIRECT'):
            with self.subTest(rule=invalid):
                self.assertTrue(validate_rule_file([invalid], 'Speedtest.list'))

    def test_invalid_incremental_input_fails_before_generation(self):
        import os
        for value in ('[', 'null', '{}', '"AI.list"', '["missing.list"]', '[1]'):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                with patch.object(generator, 'RULE_DIR', root), patch.object(generator, 'MANUAL_DIR', root/'Manual'), patch.object(generator, 'process_rule') as process, patch.dict(os.environ, {'CHANGED_RULESETS': value}):
                    with self.assertRaises(ValueError):
                        generator.main()
                    process.assert_not_called()

    def test_global_validation_failure_preserves_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root/'Global.list'
            content = '# TOTAL: 2\nDOMAIN,shared.example\nNOT-A-RULE,broken\n'
            p.write_text(content)
            (root/'AI.list').write_text('DOMAIN,shared.example\n')
            with patch.object(generator, 'RULE_DIR', root), self.assertRaises(generator.RuleValidationError):
                generator.prune_global_first_match_overlaps()
            self.assertEqual(p.read_text(), content)

    def test_incremental_service_removal_restores_global_coverage(self):
        import os
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/'AI.list').write_text('DOMAIN,shared.example\n')
            (root/'Global.list').write_text('# TOTAL: 1\nDOMAIN,global.example\n')
            specs = {
                'AI.list': ('AI', [('AI', 'https://example.test/ai', None)]),
                'Global.list': ('Global', [('Global', 'https://example.test/global', None)]),
            }
            responses = {
                'https://example.test/ai': ['DOMAIN,new-ai.example'],
                'https://example.test/global': ['DOMAIN,shared.example', 'DOMAIN,global.example'],
            }
            with patch.object(generator, 'RULE_DIR', root), patch.object(generator, 'MANUAL_DIR', root/'Manual'), patch.object(generator, 'RULE_SPECS', specs), patch.object(generator, 'fetch_source', side_effect=lambda url, fmt: responses[url]), patch.dict(os.environ, {'CHANGED_RULESETS': '["AI.list"]', 'GITHUB_EVENT_NAME': ''}):
                generator.main()
            self.assertNotIn('DOMAIN,shared.example', (root/'AI.list').read_text())
            self.assertIn('DOMAIN,shared.example', (root/'Global.list').read_text())

    def test_empty_or_unrelated_incremental_selection_does_not_expand(self):
        import os
        for selection, expected in [('[]', []), ('["China.list"]', ['China.list'])]:
            with self.subTest(selection=selection), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                with patch.object(generator, 'RULE_DIR', root), patch.object(generator, 'MANUAL_DIR', root/'Manual'), patch.object(generator, 'process_rule') as process, patch.object(generator, 'prune_global_first_match_overlaps'), patch.dict(os.environ, {'CHANGED_RULESETS': selection, 'GITHUB_EVENT_NAME': ''}):
                    generator.main()
                self.assertEqual([call.args[0] for call in process.call_args_list], expected)

    def test_late_source_failure_preserves_entire_batch(self):
        import os
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            originals = {'AI.list': b'DOMAIN,old-ai.example\n', 'Global.list': b'DOMAIN,old-global.example\n'}
            for name, data in originals.items(): (root/name).write_bytes(data)
            specs = {'AI.list': ('AI', [('AI', 'https://example.test/ai', None)]),
                     'Global.list': ('Global', [('Global', 'https://example.test/global', None)])}
            with patch.object(generator, 'RULE_DIR', root), patch.object(generator, 'MANUAL_DIR', root/'Manual'), patch.object(generator, 'RULE_SPECS', specs), patch.object(generator, 'fetch_source', side_effect=[['DOMAIN,new-ai.example'], OSError('source unavailable')]), patch.dict(os.environ, {'CHANGED_RULESETS': '["AI.list"]', 'GITHUB_EVENT_NAME': ''}):
                with self.assertRaises(OSError): generator.main()
                self.assertEqual(generator.RULE_DIR, root)
            for name, data in originals.items(): self.assertEqual((root/name).read_bytes(), data)

    def test_diff_report_markdown_ends_with_single_newline(self):
        import manifest
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            rule_dir = root / 'Rule'
            manifest_dir = rule_dir / '.manifests'
            scripts_dir = root / 'scripts'
            manifest_dir.mkdir(parents=True)
            scripts_dir.mkdir()
            (rule_dir / 'AI.list').write_text('DOMAIN,new.example\n', encoding='utf-8')
            (manifest_dir / 'AI.manifest').write_text('0123456789ab\tManual Rules\n', encoding='utf-8')
            report_md = scripts_dir / 'diff_report.md'
            report_json = scripts_dir / 'diff_report.json'
            with patch.object(manifest, 'ROOT', root), \
                    patch.object(manifest, 'RULE_DIR', rule_dir), \
                    patch.object(manifest, 'MANIFEST_DIR', manifest_dir), \
                    patch.object(manifest, 'REPORT_MD', report_md), \
                    patch.object(manifest, 'REPORT_JSON', report_json), \
                    patch.object(manifest, 'git_show_previous', return_value={}), \
                    patch.object(manifest, 'git_show_text', return_value=''):
                self.assertEqual(manifest.diff_manifests(), 0)
            content = report_md.read_text(encoding='utf-8')
            self.assertTrue(content.endswith('\n'))
            self.assertFalse(content.endswith('\n\n'))
