# SPDX-License-Identifier: BSD-2-Clause
"""Exercise local documentation discovery without a Git checkout."""
from pathlib import Path
import tempfile
import unittest

from check import check_markdown_links


class MarkdownLinks(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()

    def test_private_roots_are_not_documentation(self):
        for name in ('work', 'distfiles', 'stage', 'logs', 'secrets', '.tmp', '.jj'):
            folder = self.root / name / 'batch'
            folder.mkdir(parents=True)
            (folder / 'fragment.md').write_text('[partial](missing.md)')
            (folder / 'opaque.md').write_bytes(b'\xff')
        check_markdown_links(self.root)

    def test_new_documents_and_nested_work_are_checked(self):
        folder = self.root / 'docs' / 'work'
        folder.mkdir(parents=True)
        page = folder / 'new.md'
        page.write_text('[guide](../../README.md#usage)')
        (self.root / 'README.md').write_text('# Usage')
        check_markdown_links(self.root)
        page.write_text('[guide](missing.md)')
        with self.assertRaisesRegex(ValueError, 'broken local file link: docs/work/new[.]md: missing[.]md'):
            check_markdown_links(self.root)

    def test_broken_root_link_still_fails_with_scratch(self):
        (self.root / 'work').mkdir()
        (self.root / 'work/fragment.md').write_bytes(b'\\xff')
        (self.root / 'README.md').write_text('[guide](missing.md)')
        with self.assertRaisesRegex(ValueError, 'broken local file link: README[.]md: missing[.]md'):
            check_markdown_links(self.root)


if __name__ == '__main__':
    unittest.main()
