# SPDX-License-Identifier: BSD-2-Clause
"""Offline controls for the native import source set. No archive code runs."""
import errno
from functools import wraps
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import prepare_import_sources as intake


def private_fixture(test):
    @wraps(test)
    def run_case(self):
        self.root = Path(tempfile.mkdtemp(prefix='origins-import-')).resolve()
        try:
            self.setup_files()
            test(self)
        except BaseException:
            print('Retained import fixture: ' + ascii(str(self.root)),
                  file=sys.stderr)
            raise
        else:
            shutil.rmtree(self.root)
    return run_case


class ImportSourcesTests(unittest.TestCase):
    def test_compiler_image_fixture(self):
        # Compare as data only. Never invoke Make or a host compiler.
        fixture = ROOT / 'tests/fixtures/developer-build'
        receipt = ROOT / 'docs/evidence/developer-bootstrap/observations.json'
        inputs = json.loads(receipt.read_text())['inputs']
        self.assertEqual(set(inputs), {'main.c', 'answer.c', 'answer.h'})
        for name, digest in inputs.items():
            self.assertEqual(hashlib.sha256((fixture / name).read_bytes()).hexdigest(), digest)

        # Only these four direct calls have the required header grants and
        # unindexed archive. Extra commands or Make expansions need review.
        rules = (fixture / 'Makefile.cc').read_bytes().decode('ascii')
        self.assertEqual(rules.split('\n'), [
            '# SPDX-License-Identifier: BSD-2-Clause',
            'program: main.o libanswer.a', '\t/bin/cc main.o libanswer.a -o program',
            'libanswer.a: answer.o', '\t/bin/cc -ar answer.o -o libanswer.a',
            'main.o: main.c answer.h', '\t/bin/cc -c main.c answer.h -o main.o',
            'answer.o: answer.c answer.h', '\t/bin/cc -c answer.c answer.h -o answer.o',
            '',
        ])

    def test_developer_sources_match_observed_records(self):
        evidence = ROOT / 'docs/evidence/build-tools/observations.json'
        records = json.loads(evidence.read_text())['packages']
        self.assertEqual(set(records), {'make/4.4.1', 'ninja/1.13.2', 'pkgconf/3.0.11'})
        for package, observed in records.items():
            with self.subTest(package=package):
                record = ROOT / 'packages/base' / package / 'source.kv'
                self.assertEqual(hashlib.sha256(record.read_bytes()).hexdigest(),
                                 observed['record_sha256'])
                fields = record.read_text(encoding='ascii').splitlines()
                self.assertEqual(fields[-4:], [
                    'source_hash=' + observed['sha256'],
                    'source_size=' + str(observed['bytes']),
                    'verification_result=defer',
                    'result_label=source-authenticity-not-proven'])

    def test_headless_reference_inputs(self):
        report = json.loads((ROOT / 'docs/evidence/headless-fit/observations.json').read_text())
        for name in ('packages/base/toybox/0.8.14/source.kv',
                     'packages/base/pkgconf/3.0.11/source.kv',
                     'docs/evidence/llvm-core/inspection.json',
                     'tests/fixtures/developer-build/pkgconf/origins-answer.pc',
                     'tests/fixtures/developer-build/pkgconf/origins-detail.pc'):
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(),
                                 report['inputs'][name])
        applets = report['diagnostics']
        self.assertEqual(set(applets), {'stat', 'df', 'du', 'uptime', 'free', 'ps', 'top'})
        self.assertEqual([name for name, row in applets.items() if row['import_trial']], ['stat'])
        queries = report['queries']
        self.assertEqual([q['exit'] for q in queries], [0, 0, 0, 0, 1, 0, 0, 0, 1])
        self.assertEqual([q['stdout'].split() for q in queries], [
            ['3.0.7'], ['99.0.0'], ['1.4.0'], [], [], ['-I/target/include/answer'],
            ['-L/target/lib', '-lanswer'], ['-L/target/lib', '-lanswer', '-ldetail'], []])
        self.assertEqual([i for i, q in enumerate(queries)
                          if 'PKG_CONFIG_PATH' in q['environment']], [1])

    def test_llvm_release_inputs(self):
        evidence = ROOT / 'docs/evidence/llvm/observations.json'
        report = json.loads(evidence.read_text())
        expected = {'lld', 'compiler-rt', 'libcxx', 'libcxxabi', 'libunwind',
                    'llvm-cmake', 'llvm-runtimes', 'llvm-third-party'}
        self.assertEqual(set(report['measured']), expected)
        core = ROOT / 'docs/evidence/llvm-core/observations.json'
        compiler = json.loads(core.read_text())['measured']
        self.assertEqual(set(compiler), {'llvm', 'clang'})
        for package, item in compiler.items():
            original = report['remote_only'][package]
            for key in ('archive', 'bytes', 'sha256'):
                self.assertEqual(item[key], original[key])
        for package, item in (report['measured'] | compiler).items():
            with self.subTest(package=package):
                record = ROOT / 'packages/base' / package / '21.1.8/source.kv'
                archive = package.removeprefix('llvm-') + '-21.1.8.src.tar.xz'
                url = 'https://github.com/llvm/llvm-project/releases/download/llvmorg-21.1.8/'
                self.assertEqual(record.read_text(encoding='ascii').splitlines(), [
                    'record_type=source', 'source_uri=' + url + archive,
                    'source_kind=release-archive', 'source_hash_alg=sha256',
                    'source_hash=' + item['sha256'], 'source_size=' + str(item['bytes']),
                    'verification_result=defer', 'result_label=source-authenticity-not-proven'])
                self.assertEqual(hashlib.sha256(record.read_bytes()).hexdigest(),
                                 item['record_sha256'])
                self.assertEqual(intake.store.identity(item['sha256'], str(item['bytes'])),
                                 item['bytes'])

    def test_llvm_prior_combined_archive_stays_unselected(self):
        evidence = ROOT / 'docs/evidence/llvm/observations.json'
        blocked = json.loads(evidence.read_text())['remote_only']
        self.assertEqual(set(blocked), {'llvm', 'clang', 'llvm-project'})
        item = blocked['llvm-project']
        self.assertEqual(intake.store.identity(item['sha256'], str(item['bytes'])), 158958576)
        record = ROOT / 'packages/base/llvm-project/21.1.8/source.kv'
        self.assertFalse(record.exists())

    def setup_files(self):
        self.out = self.root / 'private output'
        self.out.mkdir(mode=0o700)
        self.files = {'example.tar.gz': b'one', 'extra.tgz': b'two'}
        for name, data in self.files.items():
            (self.root / name).write_bytes(data)
        self.plan = [(str(self.root / name), name,
                      hashlib.sha256(data).hexdigest(), len(data))
                     for name, data in self.files.items()]

    def prepare(self):
        return Path(intake.materialize(self.plan, str(self.out)))

    def incomplete(self):
        self.assertFalse(list(self.out.glob('*/sources')))

    def test_pinned_selection_and_archive_names(self):
        plan = intake.inputs('/offline', '/other/awk.tgz')
        self.assertEqual({(path, name) for path, name, _, _ in plan}, {
            ('/offline/musl-1.2.6.tar.gz', 'musl-1.2.6.tar.gz'),
            ('/offline/ncurses-6.6.tar.gz', 'ncurses-6.6.tar.gz'),
            ('/offline/zsh-5.9.2.tar.xz', 'zsh-5.9.2.tar.xz'),
            ('/offline/toybox-0.8.14.tar.gz', 'toybox-0.8.14.tar.gz'),
            ('/other/awk.tgz', 'mawk-1.3.4-20260302.tgz')})
        self.assertEqual(len(plan), 5)

    @private_fixture
    def test_record_drift_fails_before_copy(self):
        record = ROOT / 'packages/base/toybox/0.8.14/source.kv'
        expected = hashlib.sha256(record.read_bytes()).hexdigest()
        changed = self.root / 'source.kv'
        for suffix in (b'source_size=3\n', b'$(touch secret)\n', b'x'*8193):
            changed.write_bytes(record.read_bytes() + suffix)
            with self.assertRaisesRegex(ValueError, 'record'):
                intake.identity(str(changed), expected)
        self.assertEqual(list(self.out.iterdir()), [])

    @private_fixture
    def test_exact_set_private_bytes_and_repeat(self):
        first, second = self.prepare(), self.prepare()
        self.assertNotEqual(first, second)
        for directory in (first, second):
            self.assertEqual(directory.stat().st_mode & 0o777, 0o700)
            self.assertEqual({p.name: p.read_bytes() for p in directory.iterdir()},
                             self.files)
            for p in directory.iterdir():
                self.assertEqual(p.stat().st_mode & 0o777, 0o600)

    @private_fixture
    def test_truncated_or_same_size_corrupt_last_input(self):
        for data in (b'tw', b'twx'):
            (self.root / 'extra.tgz').write_bytes(data)
            with self.assertRaises(intake.store.StoreError) as error:
                self.prepare()
            self.assertEqual(error.exception.code, 'IDENTITY-MISMATCH')
            self.incomplete()

    @private_fixture
    def test_missing_and_linked_inputs(self):
        other = self.root / 'extra.tgz'
        other.unlink()
        with self.assertRaises(FileNotFoundError):
            self.prepare()
        other.symlink_to('example.tar.gz')
        with self.assertRaises(OSError) as error:
            self.prepare()
        self.assertEqual(error.exception.errno, errno.ELOOP)
        other.unlink()
        os.link(self.root / 'example.tar.gz', other)
        with self.assertRaises(intake.store.StoreError) as error:
            self.prepare()
        self.assertEqual(error.exception.code, 'TYPE-INVALID')
        self.incomplete()

    @private_fixture
    def test_parent_and_destination_conflict(self):
        self.out.chmod(0o755)
        with self.assertRaises(intake.store.StoreError) as error:
            self.prepare()
        self.assertEqual(error.exception.code, 'ROOT-INVALID')
        self.out.chmod(0o700)
        with patch.object(intake.secrets, 'token_hex', return_value='fixed'):
            first = self.prepare()
            with self.assertRaises(FileExistsError):
                self.prepare()
        self.assertEqual((first / 'extra.tgz').read_bytes(), b'two')

    @private_fixture
    def test_failed_write_retains_incomplete_output(self):
        with patch.object(intake.store, 'write_all',
                          side_effect=OSError(errno.ENOSPC, 'full')):
            with self.assertRaises(OSError) as error:
                self.prepare()
        self.assertEqual(error.exception.errno, errno.ENOSPC)
        self.incomplete()
        self.assertEqual(len(list(self.out.glob('*/pending'))), 1)

    @private_fixture
    def test_cli_distinguishes_usage_and_missing_file(self):
        for args, status in [([], 64), (['--help'], 0), (['--version'], 0),
                             ([str(self.root), '/missing', str(self.out)], 1)]:
            result = subprocess.run([sys.executable, intake.__file__, *args],
                                    capture_output=True, timeout=10)
            self.assertEqual(result.returncode, status, result.stderr)
            if status:
                self.assertEqual(result.stdout, b'')
        self.incomplete()


if __name__ == '__main__':
    unittest.main(verbosity=2)
