#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Host intake policy tests with inert synthetic tar bytes; no package code runs."""
import contextlib
import errno
import gzip
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import research_intake as intake  # noqa: E402


def archive(entries):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode='w', format=tarfile.USTAR_FORMAT) as out:
        root = tarfile.TarInfo(intake.DASH.root)
        root.type, root.mode = tarfile.DIRTYPE, 0o755
        out.addfile(root)
        for name, kind, data, mode in entries:
            member = tarfile.TarInfo(name)
            member.type, member.mode = kind, mode
            if kind in (tarfile.SYMTYPE, tarfile.LNKTYPE):
                member.linkname = '/outside'
            member.size = len(data) if kind == tarfile.REGTYPE else 0
            out.addfile(member, io.BytesIO(data) if member.isfile() else None)
    return output.getvalue()


def regular(name='configure', data=b'not executable by intake\n', mode=0o755):
    return (intake.DASH.root + '/' + name, tarfile.REGTYPE, data, mode)


class DashIntakeTests(unittest.TestCase):
    def test_exact_bytes_private_modes_and_research_receipt(self):
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            entries = [regular(), regular('COPYING', b'notice\x00\xff', 0o644)]
            plan = intake.archive_plan(gzip.compress(archive(entries)))
            result = intake.materialize(plan, str(parent))
            child = Path(result['directory'])
            self.assertEqual((child / 'source/configure').read_bytes(),
                             b'not executable by intake\n')
            self.assertEqual((child / 'source/COPYING').read_bytes(),
                             b'notice\x00\xff')
            self.assertEqual((child / 'source/configure').stat().st_mode & 0o777,
                             0o700)
            self.assertEqual((child / 'source/COPYING').stat().st_mode & 0o777,
                             0o600)
            self.assertEqual(result['status'], 'research-only')
            self.assertEqual(result['source_authority'], 'not-enrolled')
            self.assertEqual(result['sdk'], 'unbound')
            self.assertEqual(json.loads((child / 'receipt.json').read_text()),
                             result)
            self.assertFalse((child / 'receipt.pending').exists())

    def test_unsafe_paths_reject_before_materialization(self):
        for name in ('/outside', '../outside', 'another-root/file',
                     intake.DASH.root + '/../outside',
                     intake.DASH.root + '//file',
                     intake.DASH.root + '/./file',
                     intake.DASH.root + '/back\\slash',
                     intake.DASH.root + '/control\tname',
                     intake.DASH.root + '/' + 'x' * 65):
            with self.subTest(name=name), self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive([(name, tarfile.REGTYPE, b'x', 0o644)]))

    def test_links_special_types_and_special_bits_reject(self):
        for kind in (tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.FIFOTYPE,
                     tarfile.CHRTYPE, tarfile.BLKTYPE):
            with self.subTest(kind=kind), self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive([(intake.DASH.root + '/entry',
                                          kind, b'', 0o644)]))
        for mode in (0o4755, 0o2755, 0o1755):
            with self.subTest(mode=mode), self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive([regular(mode=mode)]))

    def test_duplicate_case_collision_and_file_ancestor_reject(self):
        cases = ([regular('file'), regular('file')],
                 [regular('FILE'), regular('file')],
                 [regular('file'), regular('file/child')],
                 [regular('missing/file')])
        for entries in cases:
            with self.subTest(entries=entries):
                with self.assertRaises(intake.IntakeError):
                    intake.tar_plan(archive(entries))

    def test_member_file_and_expansion_budgets(self):
        with mock.patch.object(intake, 'MAX_MEMBERS', 2):
            self.assertEqual(len(intake.tar_plan(archive([regular()]))[0]), 2)
            with self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive([regular('one'), regular('two')]))
        with mock.patch.object(intake, 'MAX_FILE', 3):
            intake.tar_plan(archive([regular(data=b'123')]))
            with self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive([regular(data=b'1234')]))
        with mock.patch.object(intake, 'MAX_EXPANDED', 1024):
            with self.assertRaises(intake.IntakeError):
                intake.archive_plan(gzip.compress(b'\x00' * 2048))

    def test_bad_formats_extended_metadata_and_trailing_data_reject(self):
        with self.assertRaises((gzip.BadGzipFile, EOFError)):
            intake.archive_plan(b'not gzip')
        with self.assertRaises(tarfile.TarError):
            intake.tar_plan(b'not tar')
        with self.assertRaises(intake.IntakeError):
            intake.tar_plan(archive([regular()]) + b'nonzero trailer')
        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode='w', format=tarfile.PAX_FORMAT) as out:
            member = tarfile.TarInfo(intake.DASH.root)
            member.type = tarfile.DIRTYPE
            member.pax_headers = {'comment': 'not in this profile'}
            out.addfile(member)
        with self.assertRaises(intake.IntakeError):
            intake.tar_plan(data.getvalue())

    def test_wrong_source_identity_and_link_input_reject(self):
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            source = parent / 'bad.gz'
            source.write_bytes(b'x')
            with self.assertRaises(intake.IntakeError):
                intake.read_archive(str(source))
            source.write_bytes(b'x' * intake.DASH.size)
            with self.assertRaises(intake.IntakeError):
                intake.read_archive(str(source))
            with self.assertRaises(intake.IntakeError):
                intake.prepare(str(source), str(parent))
            self.assertEqual([p.name for p in parent.iterdir()], ['bad.gz'])
            link = parent / 'link.gz'
            link.symlink_to(source)
            with self.assertRaises(OSError) as caught:
                intake.read_archive(str(link))
            self.assertIn(caught.exception.errno, (errno.ELOOP, errno.ENOTDIR))
            self.assertEqual(sorted(p.name for p in parent.iterdir()),
                             ['bad.gz', 'link.gz'])

    def test_parent_mode_and_links_reject_without_output(self):
        plan = intake.tar_plan(archive([regular()]))
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            unsafe = parent / 'unsafe'
            unsafe.mkdir()
            unsafe.chmod(0o755)  # Exercise rejection even under a private umask.
            with self.assertRaises(intake.store.StoreError):
                intake.materialize(plan, str(unsafe))
            self.assertEqual(list(unsafe.iterdir()), [])
            link = parent / 'link'
            link.symlink_to(unsafe, target_is_directory=True)
            with self.assertRaises(OSError) as caught:
                intake.materialize(plan, str(link))
            self.assertIn(caught.exception.errno, (errno.ELOOP, errno.ENOTDIR))
            self.assertEqual(list(unsafe.iterdir()), [])

    def test_existing_destination_never_overwritten(self):
        plan = intake.tar_plan(archive([regular()]))
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            existing = parent / 'dash-intake-existing'
            existing.mkdir()
            sentinel = existing / 'keep'
            sentinel.write_bytes(b'unchanged')
            with mock.patch.object(intake.secrets, 'token_hex', return_value='existing'):
                with self.assertRaises(FileExistsError):
                    intake.materialize(plan, str(parent))
            self.assertEqual(sentinel.read_bytes(), b'unchanged')
            self.assertEqual([p.name for p in existing.iterdir()], ['keep'])

    def test_failed_write_retains_partial_without_receipt(self):
        plan = intake.tar_plan(archive([regular()]))
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            sentinel = parent / 'keep'
            sentinel.write_bytes(b'unchanged')
            def fail(fd, data):
                os.write(fd, data[:1])
                raise OSError(errno.ENOSPC, 'synthetic disk full')
            with mock.patch.object(intake.store, 'write_all', side_effect=fail):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(OSError) as caught:
                        intake.materialize(plan, str(parent))
            self.assertEqual(caught.exception.errno, errno.ENOSPC)
            child, = parent.glob('dash-intake-*')
            self.assertEqual((child / 'source/configure').read_bytes(), b'n')
            self.assertFalse((child / 'receipt.json').exists())
            self.assertEqual(sentinel.read_bytes(), b'unchanged')

    def test_failed_publication_retains_pending_not_complete_receipt(self):
        plan = intake.tar_plan(archive([regular()]))
        with tempfile.TemporaryDirectory(prefix='origins-intake-') as temp:
            parent = Path(temp).resolve()
            with mock.patch.object(intake.os, 'rename', side_effect=OSError(errno.EIO, 'synthetic')):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(OSError):
                        intake.materialize(plan, str(parent))
            child, = parent.glob('dash-intake-*')
            self.assertTrue((child / 'receipt.pending').is_file())
            self.assertFalse((child / 'receipt.json').exists())

    def test_cli_help_version_usage_and_missing_input(self):
        for args, expected in ((['--help'], 0), (['--version'], 0),
                               ([], 64), (['--other'], 64),
                               (['/nonexistent-dash-input', '/nonexistent-parent'], 1)):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable,
                                         str(ROOT / 'tools/prepare_dash.py'), *args],
                                        stdout=subprocess.PIPE,
                                        stderr=subprocess.PIPE, timeout=10)
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected:
                    self.assertEqual(result.stdout, b'')


if __name__ == '__main__':
    unittest.main(verbosity=2)
