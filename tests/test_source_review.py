# SPDX-License-Identifier: BSD-2-Clause
"""Offline report oracles for the source catalog. Never copy package code."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def run(root, *args):
    return subprocess.run([sys.executable, '-B', 'tools/source_review.py', *args],
                          cwd=root, capture_output=True, timeout=10)


class ReviewTests(unittest.TestCase):
    def test_snapshot(self):
        result = run(ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, run(ROOT).stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['advisories'], 'not-run')
        self.assertEqual(report['counts'], dict(candidates=172, distinct_archives=170,
                         deferred=172, above_tuf_limit=0, crate_versions=1680,
                         module_requirements=329, checksum_history=233,
                         grammar_archives=243, grammar_names=247, selected_names=245))
        sources = report['sources']
        self.assertEqual(len(sources), 172)
        for key, size in [('base/llvm-project/23.1.8', '179149036'),
                          ('base/openzfs/2.4.4', '33808411'),
                          ('base/rustc-src/1.100.1', '263344852'),
                          ('base/go-bootstrap-src/1.26.12', '34253464'),
                          ('base/rust-bootstrap-src/1.99.0', '265258564'),
                          ('base/rust-llvm/0a5579eb649d3634a9c30ac873300cc2944fa070',
                           '277756415')]:
            self.assertEqual(sources[key]['source_size'], size)
            self.assertFalse(sources[key]['above_tuf_limit'])
            self.assertEqual(sources[key]['coverage'], 'unknown')
            self.assertNotIn(key, report['toolchains'].values())
        self.assertIsNone(report['rust_llvm_uncollected'])
        self.assertEqual(report['rust_llvm'], 'base/rust-llvm/0a5579eb649d3634a9c30ac873300cc2944fa070')
        self.assertEqual(report['toolchains']['rust'], 'base/rust/1.100.1')
        self.assertEqual(sources['base/bash/5.3']['source_size'], '11355854')
        self.assertEqual(sources['base/coreutils/9.12']['source_size'], '6704996')
        self.assertNotIn('base/bash/5.3.20', sources)
        names = {key.split('/')[1] for key in sources}
        self.assertTrue({'curl', 'llvm', 'clang', 'lld', 'musl', 'make'} <= names)
        self.assertFalse({'c-ares', 'ed', 'file', 'lzip', 'help2man', 'readline'} & names)
        self.assertTrue(all(item['verification_result'] == 'defer' for item in sources.values()))
        dash = sources['base/dash/0.5.13.5']
        self.assertEqual(dash['coverage'], 'unknown')
        self.assertTrue(dash['source_uri'].startswith('http://'))
        self.assertEqual(report['toolchains']['go'], 'base/go/1.27.5')
        self.assertEqual(len(report['fzf']['requirements']), 11)
        self.assertEqual(sum(r['required_by']['fzf'] == 'direct'
                             for r in report['fzf']['requirements']), 7)
        self.assertEqual(len(report['fzf']['checksum_history']), 32)
        self.assertEqual(len(report['helix']['crates']), 308)
        self.assertEqual(sorted(report['helix']['excluded']), ['gemini', 'wren'])
        alt = report['helix']['gotmpl']
        self.assertIn('/dannylongeuay/', alt['repository'])
        self.assertIn('/ngalaiko/', alt['url'])
        self.assertTrue(alt['url'].endswith(alt['revision']))

    def test_installed_desktop(self):
        result = run(ROOT, '--desktop-installed')
        self.assertEqual((result.returncode, result.stderr), (0, b''))
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['launch_abi'], 'aether-installed-af-unix-v1')
        self.assertEqual(report['ledger_sha256'],
                         '57561d005e1444a1396e835f02bcb7e46760b7deaae1c3612d406bf9b297f729')
        self.assertEqual(report['host_compiler']['archive'], 'go1.27.2.darwin-arm64.tar.gz')
        self.assertEqual(report['host_compiler']['decision'], 'hold')
        sources = report['sources']
        self.assertEqual(len(sources), 15)
        self.assertEqual(sum(s['bytes'] for s in sources.values()), 13047824)
        self.assertTrue(all(s['decision'] == 'hold' for s in sources.values()))
        for name, desktop, base in [('libmd', '1.1.0', '1.3.0'), ('zlib', '1.4', '1.4')]:
            row = sources[f'desktop/{name}/{desktop}']
            other = row['base_comparison']
            self.assertEqual(other['record'], f'base/{name}/{base}')
            self.assertNotEqual(row['sha256'], other['sha256'])
        row = sources['desktop/zlib/1.4']
        other = row['base_comparison']
        self.assertTrue(row['archive'].endswith('.tar.xz'))
        self.assertTrue(other['uri'].endswith('.tar.gz'))
        packages = report['packages']
        names = ['xvfb-aether', 'aether-desktop', 'fvwm-mfl', 'go-command-client']
        self.assertEqual([p['name'] for p in packages], names)
        self.assertEqual([p['depends'] for p in packages], [[], *[[n] for n in names[:-1]]])
        self.assertEqual([len(p['notices']) for p in packages], [54, 66, 0, 1])
        self.assertEqual([p['prebuilt_manager'] for p in packages], [False, True, True, False])
        for p in packages:
            self.assertTrue(p['gap'])
            self.assertEqual(p['decision'], 'hold')
            self.assertEqual(p['source_to_payload'], 'unknown')
            self.assertEqual(p['output_receipt'], 'digest-map-matched')
        self.assertEqual(report['payload_verification'], 'not-run')
        receipt = ROOT / 'docs/evidence/desktop-payloads/installed.json'
        files = json.loads(receipt.read_bytes())['files']
        entries = [f for p in packages for f in [p['executable'], *p['notices']]]
        self.assertEqual(len(entries), 125)
        self.assertEqual({f['input']: f['sha256'] for f in entries}, files)
        self.assertEqual(len(packages[0]['review_sources']), 15)
        self.assertEqual(packages[3]['review_tools'], ['host_compiler'])
        self.assertEqual(report['archive_verification'], 'not-run')
        self.assertEqual(report['advisories'], 'not-run')

    def test_visible_comparison(self):
        result = run(ROOT, '--desktop-visible')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, run(ROOT, '--desktop-visible').stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report['decision'], 'hold')
        self.assertEqual(report['payload_verification'], 'not-run')
        self.assertEqual(report['unchanged'], 122)
        self.assertEqual(set(report['changed']), {'installed/Xvfb', 'installed/fvwm3',
                                                  'installed/FvwmMFL'})
        self.assertEqual(set(report['added']), {'installed/aether-terminal',
                         'installed/aether-display', 'installed/aether-visible-manager.argv',
                         'notices/aether/cJSON-LICENSE.txt'})
        self.assertEqual(len(report['packages']), 6)
        self.assertTrue(all(p['decision'] == 'hold' for p in report['packages']))
        entries = [e for p in report['packages'] for e in p['files']]
        self.assertEqual(len(entries), 129)
        receipt = ROOT / 'docs/evidence/desktop-payloads/installed-visible.json'
        self.assertEqual({e['input']: e['sha256'] for e in entries},
                         json.loads(receipt.read_bytes())['files'])
        self.assertEqual(report['source_authentication'], 'not-run')
        self.assertEqual(run(ROOT, '--desktop-visible', '--desktop-installed').returncode, 64)

    def test_visible_drift(self):
        root = self.fixture()
        for folder in ('desktop-installed', 'desktop-payloads', 'terminal-53'):
            path = Path('docs/evidence') / folder
            shutil.copytree(ROOT / path, root / path)
        for path in ('packages/desktop/visible-abi.json',
                     'packages/inputs/installed/aether-visible-manager.argv'):
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, target)
        def blocked():
            result = run(root, '--desktop-visible')
            self.assertEqual((result.returncode, result.stdout), (2, b''), result.stderr)
            self.assertIn(b'[BLOCKED]', result.stderr)
        self.assertEqual(run(root, '--desktop-visible').returncode, 0)
        for name in ('packages/inputs/aether-desktop-installed-visible.json',
                     'packages/desktop/visible-abi.json',
                     'packages/inputs/installed/aether-visible-manager.argv',
                     'docs/evidence/terminal-53/terminal.map',
                     'docs/evidence/terminal-53/receipt.json',
                     'docs/evidence/desktop-payloads/installed-visible.json'):
            with self.subTest(name=name):
                path = root / name
                data = path.read_bytes()
                path.write_bytes(data[:-1] + b'!')
                blocked()
                path.unlink()
                blocked()
                path.symlink_to(ROOT / name)
                blocked()
                path.unlink()
                path.write_bytes(data)
        path.write_bytes((path.parent / 'installed.json').read_bytes())
        blocked()

    def test_desktop_receipt(self):
        root = self.fixture()
        evidence = Path('docs/evidence')
        shutil.copytree(ROOT / evidence / 'desktop-installed', root / evidence / 'desktop-installed')
        source = ROOT / evidence / 'desktop-payloads/installed.json'
        target = root / evidence / 'desktop-payloads/installed.json'
        target.parent.mkdir()
        def blocked():
            result = run(root, '--desktop-installed')
            self.assertEqual((result.returncode, result.stdout), (2, b''), result.stderr)
            self.assertIn(b'[BLOCKED]', result.stderr)
        blocked()
        target.symlink_to(source)
        blocked()
        target.unlink()
        raw = source.read_bytes()
        data = json.loads(raw)
        for value in (data['manifest_sha256'], data['files']['installed/Xvfb']):
            target.write_bytes(raw.replace(value.encode(), b'0' * 64))
            blocked()
        for change in ('missing', 'extra'):
            files = json.loads(raw)['files']
            if change == 'missing':
                del files['notices/go-command-client/LICENSE.go']
            else:
                files['installed/unlisted'] = '0' * 64
            target.write_text(json.dumps(dict(data, files=files)))
            blocked()
        target.write_bytes(raw)
        self.assertEqual(run(root, '--desktop-installed').returncode, 0)

    def test_desktop_drift(self):
        root = self.fixture()
        before = run(root).stdout
        folder = Path('docs/evidence/desktop-installed')
        def blocked():
            result = run(root, '--desktop-installed')
            self.assertEqual((result.returncode, result.stdout), (2, b''), result.stderr)
            self.assertIn(b'[BLOCKED]', result.stderr)
        blocked()
        dest = shutil.copytree(ROOT / folder, root / folder)
        payloads = Path('docs/evidence/desktop-payloads')
        shutil.copytree(ROOT / payloads, root / payloads)
        ledger = dest / 'aether-desktop-installed.json'
        raw = ledger.read_bytes()
        for token in (b'aether-installed-af-unix-v1', b'go1.27.2', b'LICENSE.go', b'fvwm-mfl'):
            self.assertIn(token, raw)
            ledger.write_bytes(raw.replace(token, b'diskless'))
            blocked()
        for field in ('inputs', 'packages'):
            data = json.loads(raw)
            data[field].reverse()
            ledger.write_text(json.dumps(data))
            blocked()
            data[field].append(data[field][0])
            ledger.write_text(json.dumps(data))
            blocked()
        ledger.write_bytes(raw)
        source = dest / 'zlib.kv'
        source.write_bytes(source.read_bytes() + b'changed=1\n')
        blocked()
        source.unlink()
        blocked()
        shutil.copyfile(root / 'packages/base/zlib/1.4/source.kv', source)
        blocked()
        source.unlink()
        source.symlink_to(ROOT / folder / 'zlib.kv')
        blocked()
        source.unlink()
        shutil.copyfile(ROOT / folder / 'zlib.kv', source)
        self.assertEqual(run(root, '--desktop-installed').returncode, 0)
        (dest / 'extra.kv').write_bytes(source.read_bytes())
        blocked()
        self.assertEqual(run(root).stdout, before)
        self.assertEqual(run(root, '--desktop-installed', '--apply').returncode, 64)

    def test_command(self):
        for option in ('--version', '--help'):
            result = run(ROOT, option)
            self.assertEqual((result.returncode, result.stderr), (0, b''))
            self.assertTrue(result.stdout)
        bad = run(ROOT, '--help', '--apply')
        self.assertEqual((bad.returncode, bad.stdout), (64, b''))
        self.assertIn(b'[FAILED]', bad.stderr)

    def fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        for path in [*ROOT.glob('packages/base/*/*/source.kv'),
                     *ROOT.glob('packages/inputs/*.json'),
                     ROOT / 'docs/evidence/catalog-03/observations.json',
                     *(ROOT / 'tools' / name for name in
                       ('source_review.py', 'package_choices.py', 'source_store.py'))]:
            target = root / path.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
        return root

    def rejected(self, root):
        result = run(root)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(b"[BLOCKED]", result.stderr)
        self.assertEqual(result.stdout, b'')
        self.assertNotIn(b'Traceback', result.stderr)

    def test_inert_and_invalid(self):
        root = self.fixture()
        dash = root / 'packages/base/dash/0.5.13.5'
        (dash / 'package.mk.in').write_text('x := $(shell touch EXECUTED)\n')
        (dash / 'phases.sh.in').write_text('touch EXECUTED\n')
        self.assertEqual(run(root).returncode, 0)
        self.assertFalse(list(root.rglob('EXECUTED')))
        retired = 'base/c-ares/1.34.9/source.kv'
        target = root / 'packages' / retired
        target.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / 'docs/evidence/retired-sources' / retired, target)
        self.rejected(root)
        target.parents[1].rename(root / 'retired')
        self.assertEqual(run(root).returncode, 0)
        source = dash / 'source.kv'
        good = source.read_bytes()
        for bad in [good + b'source_size=1\n', good.replace(b'defer', b'pass'),
                    good.replace(b'261540', b'261541'), b'x' * 4097]:
            source.write_bytes(bad)
            self.rejected(root)
        source.rename(dash / 'other')
        self.rejected(root)
        (dash / 'other').write_bytes(good)
        source.symlink_to('other')
        self.rejected(root)

    def test_index_and_path_drift(self):
        root = self.fixture()
        fork, = root.glob('packages/base/rust-llvm/*/source.kv')
        original = fork.read_bytes()
        fork.write_bytes(original.replace(b'/rust-lang/', b'/llvm/'))
        self.rejected(root)
        fork.write_bytes(original)
        index = root / 'packages/inputs/modules.json'
        good = index.read_bytes()
        index.write_bytes(good + b' ')
        self.rejected(root)
        index.write_bytes(good)
        base = root / 'packages/base'
        (base / 'extra').symlink_to(base / 'dash', target_is_directory=True)
        self.rejected(root)
        (base / 'extra').unlink()
        (base / 'dash').rename(root / 'removed')
        self.rejected(root)


if __name__ == '__main__':
    unittest.main()
