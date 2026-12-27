# SPDX-License-Identifier: BSD-2-Clause
"""Read-only package authoring checks and synthetic manual staging."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import unittest

from test_package_drafts import PACKAGES, ROOT, fixture

TOOL = ROOT / 'tools/package_choices.py'


def digest(data):
    return hashlib.sha256(data).hexdigest()


class ChoiceTests(unittest.TestCase):
    def command(self, *args, code=0, tool=TOOL):
        proc = subprocess.run([sys.executable, '-B', tool, *args], capture_output=True,
                              env={'PATH': os.defpath, 'USE': '-docs', 'ORIGINS_DOCS': 'no'},
                              timeout=5)
        self.assertEqual(proc.returncode, code, proc.stderr)
        if code:
            self.assertEqual(proc.stdout, b'')
            self.assertTrue(proc.stderr)
            self.assertNotIn(b'Traceback', proc.stderr)
            self.assertNotIn(b'\x1b', proc.stderr)
        else:
            self.assertEqual(proc.stderr, b'')
        return proc.stdout

    def plan(self, package, *args):
        raw = self.command(package, *args)
        result = json.loads(raw)
        self.assertEqual(result['schema'], 'origins-choices-v1')
        self.assertEqual(result['status'], 'preview-only')
        encoded = json.dumps(result['selection'], sort_keys=True, separators=(',', ':')) + '\n'
        self.assertEqual(digest(encoded.encode()), result['selection_sha256'])
        return result

    def test_vanilla_and_identity(self):
        self.assertIn(b'--use', self.command('--help'))
        self.assertIn(b'1.0', self.command('--version'))
        for name, version in PACKAGES.items():
            pkg = 'base/' + name
            default = self.plan(pkg)
            self.assertEqual(default, self.plan(pkg))
            selected = default['selection']
            self.assertEqual(selected['patches'], [])
            self.assertEqual(selected['package'], pkg)
            self.assertEqual(selected['version'], version)
            root = ROOT / 'packages' / pkg / version
            self.assertEqual(default['modification'], 'vanilla')
            self.assertEqual(default['source']['verification_result'], 'defer')
            self.assertEqual(default['source'], dict(line.split('=', 1) for line in
                             (root / 'source.kv').read_text().splitlines()))
            for f in ('source.kv', 'phases.sh.in', 'package.mk.in'):
                self.assertEqual(selected['inputs'][f], digest((root / f).read_bytes()))
            if name in ('make', 'dash'):
                self.assertEqual(selected['environment'], {'ORIGINS_DOCS': 'yes'})
            else:
                self.assertIn('miniconfig', selected['inputs'])
                self.assertEqual(selected['environment'], {})
                self.assertTrue(selected['fixed'])

    def test_docs_profile_and_override_reach_stage(self):
        for name in ('make', 'dash'):
            pkg = 'base/' + name
            default = self.plan(pkg)
            for args, docs, reason in [(('--profile', 'lean'), 'no', 'profile'),
                                       (('--use=-docs',), 'no', 'explicit'),
                                       (('--profile', 'lean', '--use=+docs'), 'yes', 'explicit')]:
                result = self.plan(pkg, *args)
                self.assertEqual(result['decisions']['docs']['from'], reason)
                self.assertEqual(result['selection_sha256'] == default['selection_sha256'], docs == 'yes')
                env = result['selection']['environment']
                self.assertEqual(env, {'ORIGINS_DOCS': docs})
                with fixture(name) as case:
                    if name == 'make':
                        case.stage.mkdir(parents=True)
                        (case.source / 'doc').mkdir()
                        (case.source / 'doc/make.1').write_text('manual')
                        (case.source / 'make').write_text('fixture')
                    run = case.run('stage-install', changes=env)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    share = case.stage / 'usr/share'
                    self.assertEqual((share / 'licenses' / name / 'copying.txt').read_bytes(),
                                     (case.source / 'COPYING').read_bytes())
                    if name == 'make':
                        self.assertEqual((share / 'man/man1/make.1').exists(), docs == 'yes')
                    else:
                        self.assertEqual('install-data' in [e['argv'][-1] for e in case.events()],
                                         docs == 'yes')

    def test_named_corrections_are_scoped(self):
        for pkg, flag, pin in [
            ('base/make', 'grep-status', 'f3f07bed39b032edbfd1fc1ae2565ce58081f2a07e364ebeff0cd9bcd5981588'),
            ('base/toybox-dev', 'line-read', '15a45881354a030f3a9b5b7fe9c28f5a6a54ce20453cc9b51e0bdc2971db2462')]:
            default = self.plan(pkg)
            result = self.plan(pkg, '--use=+' + flag)
            patch, = result['selection']['patches']
            self.assertEqual(patch['sha256'], pin)
            self.assertEqual(result['modification'], 'patches-selected')
            self.assertEqual(result['base_sha256'], default['base_sha256'])
            self.assertNotEqual(result['selection_sha256'], default['selection_sha256'])
            self.assertEqual(default['selection_sha256'],
                             self.plan(pkg, '--use=-' + flag)['selection_sha256'])
        self.assertEqual(self.plan('base/make', '--use=-docs,+grep-status')['selection'],
                         self.plan('base/make', '--use=+grep-status,-docs')['selection'])

    def test_reject_choices(self):
        for args in [(), ('base/../make',), ('base/llvm',), ('base/make', '--use='),
                     ('base/make', '--use=+docs,-docs'), ('base/make', '--use=+docs,+docs'),
                     ('base/make', '--use=+nls'), ('base/make', '--use=-licenses'),
                     ('base/toybox-dev', '--use=-grep'), ('base/wc', '--use=+line-read'),
                     ('base/dash', '--use=+grep-status'), ('base/dash', '--use=+docs\x1b'),
                     ('base/dash', '--profile', 'ambient'), ('base/make', '--use=+docs', '--use=-docs'),
                     ('base/make', '--overlay', 'relative', '0'*64), ('base/dash', '--over', 'x')]:
            with self.subTest(args=args):
                self.command(*args, code=64)

    def series(self, root):
        patches = []
        for index in range(2):
            path = root / f'change-{index}.patch'
            path.write_bytes(f'opaque patch {index}\n'.encode())
            patches.append(dict(file=path.name, sha256=digest(path.read_bytes()), license='BSD-2-Clause'))
        return dict(schema='origins-overlay-v1', owner='local', name='example', package='base/make',
                    version='4.4.1', base_sha256=self.plan('base/make')['base_sha256'], patches=patches)

    def overlay(self, path, series):
        path.write_bytes(series if isinstance(series, bytes) else json.dumps(series).encode())
        return ('--overlay', str(path), digest(path.read_bytes()))

    def test_documented_series_and_profile(self):
        with fixture('make') as case:
            example = ROOT / 'docs/evidence/choices/series.json'
            pin = '9e925f34aa89cfaacf122e67babf5677cf597b879d0bfc5af5b5232f4e150c0c'
            patch = case.recipe / 'files/grep-status.patch'
            manifest = case.root / 'series.json'
            shutil.copyfile(example, manifest)
            shutil.copyfile(patch, case.root / patch.name)
            args = ('--overlay', manifest, pin)
            user = self.plan('base/make', *args)
            named = self.plan('base/make', '--use=+grep-status')
            self.assertEqual(user['selection']['patches'][0]['sha256'],
                             named['selection']['patches'][0]['sha256'])
            self.assertNotEqual(user['selection_sha256'], named['selection_sha256'])
            lean = self.plan('base/make', '--profile', 'lean', *args)
            self.assertEqual(user['base_sha256'], lean['base_sha256'])
            self.assertNotEqual(user['selection_sha256'], lean['selection_sha256'])
            self.assertEqual(lean['selection']['environment'], {'ORIGINS_DOCS': 'no'})
            self.assertEqual(user['modification'], 'patches-selected')

    def test_exact_order_and_no_composition(self):
        with fixture('make') as case:
            series = self.series(case.root)
            path = case.root / 'series.json'
            args = self.overlay(path, series)
            original = self.plan('base/make', *args)
            self.assertEqual(original['selection']['patches'], series['patches'])
            self.assertEqual(original['selection']['overlay']['sha256'], args[-1])
            self.command('base/dash', *args, code=2)
            self.command('base/make', '--use=+grep-status', *args, code=2)
            self.command('base/make', *args, *args, code=64)
            series['patches'].reverse()
            changed = self.overlay(path, series)
            self.command('base/make', *args, code=2)
            self.assertNotEqual(self.plan('base/make', *changed)['selection_sha256'],
                                original['selection_sha256'])
            (case.root / 'change-0.patch').write_bytes(b'changed')
            self.command('base/make', *changed, code=2)
            self.assertEqual(self.plan('base/make')['selection']['patches'], [])

    def test_reject_bad_series(self):
        with fixture('make') as case:
            series = self.series(case.root)
            path = case.root / 'series.json'
            a, b = series['patches']
            for data in [b'[]', b'x'*8193, b'['*1500, b'{"name":"first",'+json.dumps(series).encode()[1:],
                         dict(series, extra='shell'), dict(series, owner='base'),
                         dict(series, schema='origins-overlay-v2'), dict(series, version='4.4.2'),
                         dict(series, base_sha256='0'*64), dict(series, patches=[]),
                         dict(series, patches=[a]*17), dict(series, patches=[a,a]),
                         dict(series, patches=[a,dict(b, sha256=a['sha256'])]),
                         *[dict(series, patches=[dict(a, **edits)]) for edits in
                           ({'file':'../bad.patch'}, {'file':'/tmp/a.patch'}, {'file':'missing.patch'},
                            {'file':[]}, {'sha256':'garbage'}, {'license':''}, {'run':'true'})]]:
                self.command('base/make', *self.overlay(path, data), code=2)

    def test_no_links_or_oversized_patches(self):
        with fixture('make') as case:
            series = self.series(case.root)
            path = case.root / 'series.json'
            patch = case.root / 'change-0.patch'
            other = patch.rename(case.root / 'original')
            args = self.overlay(path, series)
            patch.symlink_to(other)
            self.command('base/make', *args, code=2)
            patch.unlink()
            os.link(other, patch)
            self.command('base/make', *args, code=2)
            patch.unlink()
            patch.write_bytes(b'x' * 1048577)
            series['patches'][0]['sha256'] = digest(patch.read_bytes())
            self.command('base/make', *self.overlay(path, series), code=2)
            patch.unlink()
            other.rename(patch)
            self.overlay(path, self.series(case.root))
            alias = case.root / 'alias'
            alias.symlink_to(path)
            self.command('base/make', '--overlay', alias, args[-1], code=2)
            ancestor = case.root / 'through-link'
            ancestor.symlink_to(case.root)
            self.command('base/make', '--overlay', ancestor / path.name, args[-1], code=2)
            self.command('base/make', *args)

    def test_changed_recipe_is_never_run(self):
        with fixture('make') as case:
            tools = case.root / 'tools'
            tools.mkdir()
            for f in (TOOL, TOOL.with_name('source_store.py')):
                shutil.copyfile(f, tools / f.name)
            pkg = case.root / 'packages/base/make/4.4.1'
            shutil.copytree(case.recipe, pkg)
            shutil.copyfile(ROOT / 'packages/choices.json', case.root / 'packages/choices.json')
            tool = tools / TOOL.name
            self.command('base/make', tool=tool)
            canary = case.root / 'ran'
            for name in ('files/grep-status.patch', 'package.mk.in', 'source.kv', 'phases.sh.in'):
                path = pkg / name
                initial = path.read_bytes()
                path.write_text(f'$(shell touch "{canary}")\n')
                self.command('base/make', '--use=+grep-status', code=2, tool=tool)
                self.assertFalse(canary.exists())
                path.write_bytes(initial)
            catalog = case.root / 'packages/choices.json'
            catalog.write_bytes(catalog.read_bytes().replace(b'"grep-status": "no"', b'"grep-status": "yes"'))
            self.command('base/make', code=2, tool=tool)


if __name__ == '__main__':
    unittest.main(verbosity=2)
