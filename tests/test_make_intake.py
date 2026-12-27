#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Make intake uses the ordinary no-link policy. Fixtures contain no program."""
import hashlib
import io
import json
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import research_intake as intake  # noqa: E402


class MakeIntakeTests(unittest.TestCase):
    def test_archive_and_recipe_match(self):
        record = ROOT / 'packages/base/make/4.4.1/source.kv'
        raw = record.read_bytes()
        # The Aether #296 intake checks the entire record before parsing it.
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         '3e7e05c44a6db49858474c536f9c3403157ff9d02d62c2e07a4ebe7f414bd3f3',
                         'Make source record changed since the reviewed Aether disk trial')
        fields = dict(row.split('=', 1) for row in raw.decode('ascii').splitlines())
        profile = intake.MAKE
        self.assertEqual(profile.root, 'make-4.4.1')
        self.assertEqual(fields['source_hash'], profile.digest)
        self.assertEqual(int(fields['source_size']), profile.size)
        self.assertEqual(fields['verification_result'], 'defer')
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp).resolve()
            archive = parent / 'make.tar.gz'
            archive.write_bytes(bytes(profile.size))
            with self.assertRaisesRegex(intake.IntakeError, 'SHA256'):
                intake.prepare(str(archive), str(parent), profile)
            self.assertEqual(list(parent.iterdir()), [archive])

    def test_no_links_or_escape(self):
        for name, kind in [('build.sh', tarfile.REGTYPE), ('../escape', tarfile.REGTYPE),
                           ('alias', tarfile.SYMTYPE), ('alias', tarfile.LNKTYPE)]:
            with self.subTest(name=name, kind=kind):
                buf = io.BytesIO()
                with tarfile.open(fileobj=buf, mode='w:gz') as out:
                    root = tarfile.TarInfo('make-4.4.1')
                    root.type = tarfile.DIRTYPE
                    out.addfile(root)
                    member = tarfile.TarInfo(root.name + '/' + name)
                    member.type = kind
                    member.mode = 0o755
                    if member.isfile():
                        member.size = 5
                    else:
                        member.linkname = 'COPYING'
                    out.addfile(member, io.BytesIO(b'inert'))
                data = buf.getvalue()
                profile = intake.MAKE._replace(size=len(data),
                                               digest=hashlib.sha256(data).hexdigest())
                with tempfile.TemporaryDirectory() as tmp:
                    parent = Path(tmp).resolve()
                    archive = parent / 'test.tar.gz'
                    archive.write_bytes(data)
                    if name != 'build.sh':
                        with self.assertRaises(intake.IntakeError):
                            intake.prepare(str(archive), str(parent), profile)
                        self.assertEqual(list(parent.iterdir()), [archive])
                        continue
                    receipt = intake.prepare(str(archive), str(parent), profile)
                    tree = Path(receipt['directory'])
                    self.assertEqual(receipt['schema'], 'origins-make-research-intake-v1')
                    self.assertEqual(receipt['source_authority'], 'not-enrolled')
                    self.assertEqual(json.loads((tree / 'receipt.json').read_bytes()), receipt)
                    self.assertEqual((tree / 'source/build.sh').read_bytes(), b'inert')


if __name__ == '__main__':
    unittest.main(verbosity=2)
