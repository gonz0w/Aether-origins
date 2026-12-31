# SPDX-License-Identifier: BSD-2-Clause
"""Check the offline package test runner without executing recipes."""
import ast
import subprocess
import unittest
from unittest.mock import patch

import check


class PackageGroups(unittest.TestCase):
    def test_exact_partition(self):
        for path in ('tests/test_package_drafts.py', 'tests/test_choices.py'):
            source = (check.ROOT / path).read_text()
            groups = check.package_groups(source)
            expected = [f'{cls.name}.{method.name}' for cls in ast.parse(source).body
                        if isinstance(cls, ast.ClassDef) for method in cls.body
                        if isinstance(method, ast.FunctionDef) and method.name.startswith('test_')]
            self.assertTrue(groups)
            self.assertTrue(all(1 <= len(group) <= 6 for group in groups))
            self.assertCountEqual([name for group in groups for name in group], expected)

    def test_invalid_discovery(self):
        for source in ('', 'class A:\n    def test_a(self): pass\n' * 2):
            with self.assertRaises(ValueError):
                check.package_groups(source)

    def test_worker_errors_reach_gate(self):
        for failure in (subprocess.CalledProcessError(7, 'fixture'),
                        subprocess.TimeoutExpired('fixture', 60)):
            with patch('check.subprocess.run', side_effect=failure) as run:
                with self.assertRaises(type(failure)):
                    check.run_package_tests()
                self.assertTrue(run.call_args.kwargs['check'])
                self.assertEqual(run.call_args.kwargs['timeout'], 60)


if __name__ == '__main__':
    unittest.main()
