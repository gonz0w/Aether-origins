#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Frozen Toybox research intake with inert tar fixtures."""
from contextlib import contextmanager, redirect_stderr, redirect_stdout
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import package_choices as choices  # noqa: E402
import prepare_comm as comm  # noqa: E402
import research_intake as intake  # noqa: E402
import prepare_toybox as toybox  # noqa: E402
import wc_preflight as wc  # noqa: E402

PROFILE = intake.TOYBOX
COMMENT = {'comment': 'b7ec52ac35e075caffca5d330995d44e8dbfc8c3'}
LINKS = {'tests/sha' + n + 'sum.test': 'sha1sum.test'
         for n in ('224', '256', '384', '512', '3')}
LINKS['www/index.html'] = 'about.html'


@contextmanager
def scratch():
    parent = Path(tempfile.mkdtemp(prefix='origins-toybox-')).resolve()
    try:
        yield parent
    except BaseException:
        print('Retained fixture:', parent, file=sys.stderr)
        raise
    else:
        shutil.rmtree(parent)


def archive(*, comment=COMMENT, links=LINKS, missing=False, extra=None):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT,
                      pax_headers=comment) as tar:
        def add(path, kind, data=b'', target=''):
            item = tarfile.TarInfo('toybox-0.8.14/' + path)
            item.type, item.size, item.linkname = kind, len(data), target
            tar.addfile(item, io.BytesIO(data))
        for directory in ('', 'tests', 'www'):
            add(directory, tarfile.DIRTYPE)
        for path, target in links.items():
            add(path, tarfile.SYMTYPE, target=target)
        if not missing:
            add('tests/sha1sum.test', tarfile.REGTYPE, b'inert')
        add('www/about.html', tarfile.REGTYPE, b'page')
        if extra:
            add(*extra)
    return buf.getvalue()


class ToyboxIntakeTests(unittest.TestCase):
    def test_comm_overlay_and_recipe(self):
        before = choices.preview('base/toybox', [])
        self.assertEqual(before['selection']['patches'], [])
        patch, recipe = comm.inputs()
        self.assertEqual(recipe, b'# SPDX-License-Identifier: BSD-2-Clause\n'
                         b'comm: comm.c\n\t/bin/cc $< -o $@\n')
        self.assertTrue(patch.startswith(b'--- a/toys/posix/comm.c\n+++ b/toys/posix/comm.c\n'))
        with scratch() as parent:
            overlay = parent / 'overlay'
            shutil.copytree(comm.OVERLAY, overlay)
            with mock.patch.object(comm, 'OVERLAY', overlay):
                for name in ('series.json', 'comm.patch', 'Makefile.cc', 'LICENSE.aether'):
                    with self.subTest(name=name):
                        path = overlay / name
                        original = path.read_bytes()
                        path.write_bytes(original + b'!')
                        with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                            comm.inputs()
                        path.write_bytes(original)
        self.assertEqual(before, choices.preview('base/toybox', []))

    def test_comm_rejects_wrong_archive_and_result(self):
        with scratch() as parent:
            path = parent / 'bad.gz'
            path.write_bytes(b'x' * PROFILE.size)
            with self.assertRaisesRegex(intake.IntakeError, 'SHA256'):
                comm.prepare(str(path), str(parent))
            self.assertEqual(list(parent.iterdir()), [path])
            (parent / 'comm.c').write_bytes(b'wrong port')
            with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                comm.verify_port(parent)

    def test_comm_requires_private_parent(self):
        with scratch() as parent:
            public = parent / 'public'
            public.mkdir()
            public.chmod(0o755)
            with self.assertRaises(intake.store.StoreError):
                comm.prepare('not-opened', str(public))
            link = parent / 'link'
            link.symlink_to(parent)
            with self.assertRaises(OSError):
                comm.prepare('not-opened', str(link))
            self.assertEqual(list(public.iterdir()), [])

    def test_exact_links_and_private_source_receipt(self):
        plan = intake.tar_plan(archive(), PROFILE)
        with scratch() as parent:
            receipt = intake.materialize(plan, str(parent), PROFILE)
            self.assertEqual(receipt['schema'], 'origins-toybox-research-intake-v1')
            self.assertEqual(receipt['source_authority'], 'not-enrolled')
            self.assertEqual(receipt['sdk'], 'unbound')
            root = Path(receipt['directory']) / 'source'
            self.assertEqual(root.stat().st_mode & 0o777, 0o700)
            self.assertEqual((root / 'www/about.html').read_bytes(), b'page')
            self.assertEqual({row['path']: row['link'] for row in receipt['members']
                              if 'link' in row}, LINKS)
            for path, target in LINKS.items():
                self.assertEqual(os.readlink(root / path), target)

    def test_link_target_set_and_ancestors_are_fixed(self):
        for target in ('/outside', '../www/about.html', 'sha256sum.test', 'other'):
            with self.subTest(target=target), self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive(links={**LINKS, 'tests/sha224sum.test': target}), PROFILE)
        for data in (archive(missing=True), archive(links={}),
                     archive(links={**LINKS, 'www/extra': 'about.html'}),
                     archive(extra=('tests/sha224sum.test/child', tarfile.REGTYPE)),
                     archive(extra=('tests/sha1sum.test', tarfile.DIRTYPE), missing=True),
                     archive(extra=('tests/extra', tarfile.LNKTYPE, b'', 'sha1sum.test'))):
            with self.assertRaises(intake.IntakeError):
                intake.tar_plan(data, PROFILE)

    def test_metadata_and_png_exception_are_narrow(self):
        for comment in ({}, {'comment': 'other'}, dict(COMMENT, unrelated='x')):
            with self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive(comment=comment), PROFILE)
        for name, size in (('www/other.png', 1048577), ('www/toycans.png', 1273197)):
            with self.assertRaises(intake.IntakeError):
                intake.tar_plan(archive(extra=(name, tarfile.REGTYPE, b'x' * size)), PROFILE)
        intake.tar_plan(archive(extra=('www/toycans.png', tarfile.REGTYPE,
                                       b'x' * 1273196)), PROFILE)

    def test_wrong_bytes_reject_before_private_output(self):
        with scratch() as parent:
            path = parent / 'bad.gz'
            path.write_bytes(b'x' * 3618474)
            result = subprocess.run([sys.executable, str(ROOT / 'tools/prepare_toybox.py'),
                                     str(path), str(parent)], capture_output=True, timeout=10)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(b'ORIGINS-TOYBOX-INTAKE', result.stderr)
            self.assertEqual(result.stdout, b'')
            self.assertEqual(list(parent.iterdir()), [path])

    def test_link_creation_failure_retains_files_without_receipt(self):
        with scratch() as parent, redirect_stderr(io.StringIO()):
            plan = intake.tar_plan(archive(), PROFILE)
            with mock.patch.object(os, 'symlink', side_effect=OSError('injected')):
                with self.assertRaises(OSError):
                    intake.materialize(plan, str(parent), PROFILE)
            child, = parent.iterdir()
            self.assertFalse((child / 'receipt.json').exists())
            self.assertEqual((child / 'source/tests/sha1sum.test').read_bytes(), b'inert')


class WcPreflightTests(unittest.TestCase):
    def fixture(self, *, missing=None, changed=None):
        payloads = {name: ('inert fixture ' + name).encode() for name in wc.MEMBERS}
        pins = {name: hashlib.sha256(data).hexdigest() for name, data in payloads.items()}
        if missing:
            del payloads[missing]
        if changed:
            payloads[changed] += b'!'
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT, pax_headers=COMMENT) as tar:
            def add(name, kind, data=b'', target=''):
                item = tarfile.TarInfo(PROFILE.root + '/' + name)
                item.type, item.size, item.linkname = kind, len(data), target
                tar.addfile(item, io.BytesIO(data))
            files = dict(payloads, **{'tests/sha1sum.test': b'inert', 'www/about.html': b'page'})
            directories = {''}
            for name in files:
                parts = name.split('/')
                directories.update('/'.join(parts[:i]) for i in range(1, len(parts)))
            for name in sorted(directories):
                add(name, tarfile.DIRTYPE)
            for name, data in files.items():
                add(name, tarfile.REGTYPE, data)
            for name, target in LINKS.items():
                add(name, tarfile.SYMTYPE, target=target)
        return gzip.compress(buf.getvalue()), pins

    def test_deterministic_source_facts_without_effects(self):
        compressed, pins = self.fixture()
        with (mock.patch.object(wc, 'MEMBERS', pins),
              mock.patch.object(intake, 'read_archive', return_value=compressed) as read,
              mock.patch.object(intake, 'materialize') as materialize,
              mock.patch.object(subprocess, 'run') as run):
            first = wc.check('/unused/archive')
            self.assertEqual(first, wc.check('/another/archive'))
            self.assertEqual(first['owner_extraction'], dict(archive_root='toybox-0.8.14',
                                                            destination='WRKDIR/source'))
            self.assertEqual(first['status'], 'source-preflight-only')
            self.assertEqual(first['recipe'][0]['path'], 'miniconfig')
            self.assertEqual({row['path']: row['sha256'] for row in first['members']}, pins)
            self.assertEqual(len(first['recipe']), 4)
            read.assert_called_with('/another/archive', PROFILE)
            materialize.assert_not_called()
            run.assert_not_called()

    def test_member_changes_and_missing_generators_reject(self):
        for name in wc.MEMBERS:
            for alteration in ('missing', 'changed'):
                compressed, pins = self.fixture(**{alteration: name})
                with (self.subTest(name=name, alteration=alteration),
                      mock.patch.object(wc, 'MEMBERS', pins),
                      mock.patch.object(intake, 'read_archive', return_value=compressed),
                      self.assertRaisesRegex(intake.IntakeError, 'Required source member')):
                    wc.check('/unused/archive')

    def test_recipe_drift_rejects_before_archive_read(self):
        with scratch() as parent:
            recipe = parent / 'recipe'
            shutil.copytree(wc.RECIPE, recipe)
            with mock.patch.object(wc, 'RECIPE', recipe), mock.patch.object(intake, 'read_archive') as read:
                for name in wc.RECIPE_PINS:
                    path = recipe / name
                    original = path.read_bytes()
                    path.write_bytes(original + b'!')
                    with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                        wc.check('/unused/archive')
                    path.write_bytes(original)
                read.assert_not_called()

    def test_opt_in_cli_and_bad_archive_preserve_ordinary_intake(self):
        with mock.patch.object(intake, 'main', return_value=37) as normal:
            self.assertEqual(toybox.main(['archive', 'parent']), 37)
            normal.assert_called_once_with(['archive', 'parent'], PROFILE, toybox.HELP)
        compressed, pins = self.fixture()
        with (mock.patch.object(wc, 'MEMBERS', pins),
              mock.patch.object(intake, 'read_archive', return_value=compressed),
              redirect_stdout(io.StringIO()) as output):
            self.assertEqual(toybox.main(['--wc-preflight', '/unused/archive']), 0)
            self.assertEqual(json.loads(output.getvalue())['schema'], 'origins-wc-source-preflight-v1')
        for args in (['--wc-preflight'], ['--wc-preflight', 'a', 'b']):
            with redirect_stderr(io.StringIO()):
                self.assertEqual(toybox.main(args), 64)
        with scratch() as parent:
            archive = parent / 'bad.gz'
            archive.write_bytes(b'x' * PROFILE.size)
            result = subprocess.run([sys.executable, str(ROOT / 'tools/prepare_toybox.py'),
                                     '--wc-preflight', str(archive)], capture_output=True, timeout=10)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b'')
            self.assertEqual(list(parent.iterdir()), [archive])


if __name__ == '__main__':
    unittest.main(verbosity=2)
