#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Synthetic first-party recipe controls; never builds or executes upstream code."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import shutil
import shlex
import signal
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {'make': '4.4.1', 'dash': '0.5.13.5', 'toybox': '0.8.14', 'wc': '0.8.14'}
WC_CONFIG = ('CONFIG_WC=y\nCONFIG_TOYBOX=y\n# CONFIG_TOYBOX_SUID is not set\n'
             'CONFIG_TOYBOX_HELP=y\nCONFIG_TOYBOX_HELP_DASHDASH=y\n'
             'CONFIG_TOYBOX_FLOAT=y\nCONFIG_TOYBOX_FORK=y\n')
STANDALONE = WC_CONFIG.replace('CONFIG_TOYBOX=y', '# CONFIG_TOYBOX is not set')
RECORD_ENV = ('CC', 'CC_FOR_BUILD', 'HOSTCC', 'CFLAGS', 'CPPFLAGS',
              'LDFLAGS', 'CFLAGS_FOR_BUILD', 'CPPFLAGS_FOR_BUILD',
              'CROSS_COMPILE', 'KCONFIG_CONFIG', 'KCONFIG_ALLCONFIG',
              'VERSION', 'NOSTRIP', 'OPTIMIZE', 'LDOPTIMIZE', 'CPUS',
              'NOBUILD', 'GENDIR', 'AR', 'RANLIB', 'OUTDIR', 'CONFIG_SITE')
RECORDER = '''import json, os, pathlib, sys
row = {'argv': sys.argv[1:], 'cwd': os.getcwd(),
       'environment': {k: os.environ.get(k) for k in %r}}
with open(os.environ['FIXTURE_LOG'], 'a', encoding='ascii') as stream:
    stream.write(json.dumps(row, sort_keys=True) + '\\n')
if os.environ.get('FIXTURE_PARTIAL'):
    pathlib.Path(os.environ['FIXTURE_PARTIAL']).write_bytes(b'partial')
if sys.argv[1:] == ['scripts/genconfig.sh', '-n'] and 'RAW_CONFIG' in os.environ:
    pathlib.Path('.config').write_text(os.environ['RAW_CONFIG'])
if '-E' in sys.argv:
    sys.stdout.write(os.environ['TABLE'])
    sys.exit(int(os.environ.get('CPP_EXIT', '0')))
sys.exit(int(os.environ.get('FIXTURE_EXIT', '0')))
''' % (RECORD_ENV,)


class PhaseFixture:
    def __init__(self, package):
        self.root = Path(tempfile.mkdtemp(prefix='origins recipe-')).resolve()
        self.package = package
        self.source = self.root / 'work/source'
        self.source.mkdir(parents=True)
        self.material = self.root / 'recipe'
        (self.material / 'files').mkdir(parents=True)
        (self.material / 'files/gpl-2.0.txt').write_bytes(b'synthetic GPL notice\n')
        (self.material / 'miniconfig').write_bytes(b'synthetic config\n')
        (self.source / 'COPYING').write_bytes(b'synthetic dash notice\n')
        (self.source / 'LICENSE').write_bytes(b'synthetic toybox notice\n')
        (self.source / 'toybox').write_bytes(b'synthetic artifact\x00\xff')
        self.log = self.root / 'events.jsonl'
        self.tool = self.root / 'record tool'
        self.tool.write_text('#!' + sys.executable + '\n' + RECORDER)
        self.tool.chmod(0o700)
        self.stage = self.root / 'stage' / package
        self.recipe = ROOT / 'packages/base' / package / PACKAGES[package]
        if package == 'wc':
            (self.source / '.config').write_text(STANDALONE)
        self.env = {'PATH': os.defpath, 'LANG': 'C', 'LC_ALL': 'C',
                    'ROOT': str(self.root), 'WRKDIR': str(self.root / 'work'),
                    'STAGEDIR': str(self.stage),
                    'ORIGINS_PACKAGE_DIR': str(self.material),
                    'FIXTURE_LOG': str(self.log), 'MAKE': str(self.tool),
                    'BUILD_SHELL': str(self.tool),
                    'BASH_FOR_BUILD': str(self.tool),
                    'CC': '/uninvoked/target-cc',
                    'AR': '/uninvoked/target-ar',
                    'RANLIB': '/uninvoked/target-ranlib',
                    'CC_FOR_BUILD': '/uninvoked/generator-cc',
                    'HOSTCC': '/uninvoked/host-cc', 'SED': '/uninvoked/sed',
                    'BUILD_TRIPLE': 'build-fixture',
                    'HOST_TRIPLE': 'target-fixture',
                    'CFLAGS': '-Ipath with spaces', 'CPPFLAGS': '',
                    'LDFLAGS': '-Ltarget only', 'CFLAGS_FOR_BUILD': '-Og',
                    'CPPFLAGS_FOR_BUILD': '-Igenerator only',
                    'OPTIMIZE': '-Os', 'LDOPTIMIZE': '', 'CPUS': '2'}

    def events(self):
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def run(self, *arguments, changes=None, omit=()):
        env = dict(self.env)
        env.update(changes or {})
        for name in omit:
            env.pop(name, None)
        command = [shutil.which('sh'), str(self.recipe / 'phases.sh.in'),
                   *arguments]
        process = subprocess.Popen(command, cwd=self.root, env=env,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE,
                                   start_new_session=True)
        try:
            stdout, stderr = process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass  # Group exited at the deadline; still collect the child.
            stdout, stderr = process.communicate()
            (self.root / 'timeout.stdout').write_bytes(stdout)
            (self.root / 'timeout.stderr').write_bytes(stderr)
            raise
        index = len(list(self.root.glob('phase-*.json')))
        (self.root / f'phase-{index}.stdout').write_bytes(stdout)
        (self.root / f'phase-{index}.stderr').write_bytes(stderr)
        (self.root / f'phase-{index}.json').write_text(json.dumps({
            'command': command, 'environment': env,
            'exit_code': process.returncode}, sort_keys=True) + '\n')
        return subprocess.CompletedProcess(command, process.returncode,
                                           stdout, stderr)


@contextmanager
def fixture(package):
    case = PhaseFixture(package)
    try:
        yield case
    except BaseException:
        print('Retained synthetic recipe fixture: ' + str(case.root),
              file=sys.stderr)
        raise
    else:
        shutil.rmtree(case.root)


class PackageDraftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for tool in ('sh', 'cp', 'chmod', 'mkdir', 'awk', 'mv'):
            if shutil.which(tool) is None:
                raise RuntimeError('Required host tool missing: ' + tool)

    def test_extract_and_target_test_remain_blocked(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for phase in ('extract', 'test'):
                    result = case.run(phase)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b'')
                    self.assertIn(b'BLOCKED:', result.stderr)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_bad_phase_and_arity_have_no_tool_effect(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for args in ((), ('unknown',), ('build', 'extra')):
                    self.assertEqual(case.run(*args).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_work_root_must_be_absolute_nonroot(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for path in ('relative', '/'):
                    result = case.run('build', changes={'WRKDIR': path})
                    self.assertEqual(result.returncode, 64)
                self.assertEqual(case.events(), [])

    def test_make_bootstrap_without_target_make(self):
        with fixture('make') as case:
            for phase in ('patch', 'configure', 'build'):
                result = case.run(phase, omit=('MAKE',),
                                  changes={'OUTDIR': '/outside', 'CONFIG_SITE': 'ambient'})
                self.assertEqual(result.returncode, 0, result.stderr)
            configure, build = case.events()
            self.assertEqual(configure['argv'], [
                './configure', '--prefix=/usr', '--build=build-fixture',
                '--host=target-fixture', '--disable-nls', '--without-guile',
                '--disable-load', '--disable-dependency-tracking'])
            self.assertEqual(build['argv'], ['./build.sh'])
            for event in (configure, build):
                self.assertEqual(event['cwd'], str(case.source))
                self.assertIsNone(event['environment']['OUTDIR'])
                self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                for key in ('CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS'):
                    self.assertEqual(event['environment'][key], case.env[key])

    def test_make_requires_toolchain(self):
        with fixture('make') as case:
            for key in ('CC', 'AR', 'RANLIB', 'BUILD_SHELL', 'BUILD_TRIPLE',
                        'HOST_TRIPLE', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            self.assertEqual(case.events(), [])

    def test_make_stage_payload(self):
        for docs in (None, 'yes', 'no'):
            with self.subTest(docs=docs), fixture('make') as case:
                (case.source / 'make').write_bytes(b'fixture')
                if docs != 'no':
                    (case.source / 'doc').mkdir()
                    (case.source / 'doc/make.1').write_text('manual')
                options = {} if docs is None else {'ORIGINS_DOCS': docs}
                case.stage.mkdir(parents=True)
                result = case.run('stage-install', changes=options)
                self.assertEqual(result.returncode, 0, result.stderr)
                binary = case.stage / 'usr/bin/make'
                self.assertEqual(binary.read_bytes(), b'fixture')
                self.assertEqual(binary.stat().st_mode & 0o777, 0o755)
                share = case.stage / 'usr/share'
                self.assertEqual((share / 'licenses/make/copying.txt').read_bytes(),
                                 (case.source / 'COPYING').read_bytes())
                manual = share / 'man/man1/make.1'
                if docs == 'no':
                    self.assertFalse(manual.exists())
                else:
                    self.assertEqual(manual.read_text(), 'manual')
                binary.write_bytes(b'keep')
                self.assertNotEqual(case.run('stage-install', changes=options).returncode, 0)
                self.assertEqual(binary.read_bytes(), b'keep')
                self.assertEqual(case.events(), [])

    def test_make_stage_rejects_bad_inputs(self):
        with fixture('make') as case:
            artifact = case.source / 'make'
            artifact.write_bytes(b'fixture')
            self.assertEqual(case.run('stage-install',
                                      changes={'ORIGINS_DOCS': 'maybe'}).returncode, 64)
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            artifact.unlink()
            artifact.symlink_to(case.source / 'COPYING')
            self.assertNotEqual(case.run('stage-install',
                                         changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse(case.stage.exists())
            self.assertEqual(case.events(), [])

    def test_dash_configure_keeps_arguments_and_generator_environment(self):
        with fixture('dash') as case:
            canary = case.root / 'not-created'
            flags = 'literal $(touch ' + shlex.quote(str(canary)) + ') and *'
            result = case.run('configure', changes={'CFLAGS': flags})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], [
                './configure', '--prefix=/usr', '--build=build-fixture',
                '--host=target-fixture', '--without-libedit',
                '--enable-lineno', '--disable-fnmatch', '--disable-glob',
                '--disable-tee', '--disable-memfd-create'])
            self.assertEqual(event['environment']['CFLAGS'], flags)
            self.assertEqual(event['environment']['CC_FOR_BUILD'],
                             '/uninvoked/generator-cc')
            self.assertEqual(event['environment']['CPPFLAGS_FOR_BUILD'],
                             '-Igenerator only')
            self.assertEqual(event['cwd'], str(case.source))
            self.assertFalse(canary.exists())

    def test_dash_docs_choice_keeps_notices(self):
        for choice, targets in ((None, ['install-exec', 'install-data']),
                                ('no', ['install-exec'])):
            with self.subTest(choice=choice), fixture('dash') as case:
                changes = {} if choice is None else {'ORIGINS_DOCS': choice}
                result = case.run('stage-install', changes=changes)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual([e['argv'][-1] for e in case.events()],
                                 targets)
                for event in case.events():
                    self.assertIn('DESTDIR=' + str(case.stage), event['argv'])
                notices = case.stage / 'usr/share/licenses/dash'
                self.assertEqual((notices / 'copying.txt').read_bytes(),
                                 b'synthetic dash notice\n')
                self.assertEqual((notices / 'gpl-2.0.txt').read_bytes(),
                                 b'synthetic GPL notice\n')

    def test_bad_docs_choice_rejects_before_stage(self):
        with fixture('dash') as case:
            result = case.run('stage-install', changes={'ORIGINS_DOCS': 'maybe'})
            self.assertEqual(result.returncode, 64)
            self.assertEqual(case.events(), [])
            self.assertFalse(case.stage.exists())

    def test_stage_root_and_destination_checks_precede_effects(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for changes in ({'ROOT': '/'}, {'ROOT': 'relative'},
                                {'STAGEDIR': str(case.root / 'other')}):
                    self.assertEqual(case.run('stage-install',
                                              changes=changes).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())
                self.assertFalse((case.root / 'other').exists())

    def test_toybox_configure_uses_explicit_config_and_clears_prefix(self):
        with fixture('toybox') as case:
            result = case.run('configure',
                              changes={'CROSS_COMPILE': 'unexpected-'})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], ['scripts/genconfig.sh', '-n'])
            self.assertEqual(event['environment']['KCONFIG_CONFIG'], '.config')
            self.assertEqual(event['environment']['KCONFIG_ALLCONFIG'],
                             str(case.material / 'miniconfig'))
            self.assertEqual(event['environment']['CROSS_COMPILE'], '')
            self.assertEqual(event['environment']['HOSTCC'],
                             '/uninvoked/host-cc')

    def test_toybox_parallel_budget_and_unstripped_intent(self):
        for budget in ('1', '256'):
            with self.subTest(budget=budget), fixture('toybox') as case:
                result = case.run('build', changes={'CPUS': budget,
                                                   'CROSS_COMPILE': 'wrong-'})
                self.assertEqual(result.returncode, 0, result.stderr)
                event, = case.events()
                self.assertEqual(event['argv'], ['scripts/make.sh'])
                self.assertEqual(event['environment']['CPUS'], budget)
                self.assertEqual(event['environment']['CROSS_COMPILE'], '')
                self.assertEqual(event['environment']['NOSTRIP'], '1')
                self.assertEqual(event['environment']['VERSION'], '0.8.14')
        for budget in ('0', '257', '-1', '010', '999999999999999999999',
                       '2; touch unwanted'):
            with self.subTest(budget=budget), fixture('toybox') as case:
                self.assertEqual(case.run('build',
                                          changes={'CPUS': budget}).returncode,
                                 64)
                self.assertEqual(case.events(), [])
                self.assertFalse((case.source / 'unwanted').exists())

    def test_toybox_stage_has_exact_regular_payload_and_notices(self):
        with fixture('toybox') as case:
            result = case.run('stage-install')
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = case.stage / 'usr/bin/toybox'
            self.assertEqual(payload.read_bytes(), b'synthetic artifact\x00\xff')
            self.assertEqual(payload.stat().st_mode & 0o777, 0o555)
            self.assertEqual(sorted(p.name for p in payload.parent.iterdir()),
                             ['toybox'])
            notices = case.stage / 'usr/share/licenses/toybox'
            self.assertEqual((notices / 'license.txt').read_bytes(),
                             b'synthetic toybox notice\n')
            self.assertEqual((notices / 'gpl-2.0.txt').read_bytes(),
                             b'synthetic GPL notice\n')
            self.assertFalse(any(p.is_symlink() for p in case.stage.rglob('*')))
            self.assertEqual(case.events(), [])

    def test_wc_shares_source_and_pins_owner_selection(self):
        with fixture('wc') as case:
            shared = ROOT / 'packages/base/toybox/0.8.14/source.kv'
            self.assertEqual((case.recipe / 'source.kv').read_bytes(),
                             shared.read_bytes())
            config = (case.recipe / 'miniconfig').read_bytes()
            self.assertEqual(hashlib.sha256(config).hexdigest(),
                             '9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac')

    def test_wc_adjusts_only_generated_dispatcher(self):
        with fixture('wc') as case:
            result = case.run('configure', changes={'RAW_CONFIG': WC_CONFIG,
                                                    'CROSS_COMPILE': 'bad-'})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], ['scripts/genconfig.sh', '-n'])
            self.assertEqual(event['environment']['KCONFIG_ALLCONFIG'],
                             str(case.material / 'miniconfig'))
            self.assertEqual(event['environment']['CROSS_COMPILE'], '')
            self.assertEqual((case.source / '.config').read_text(), STANDALONE)

    def test_wc_rejects_config_drift_and_retains_input(self):
        for text in (STANDALONE, WC_CONFIG + 'CONFIG_TOYBOX=y\n',
                     WC_CONFIG + '# CONFIG_WC is not set\n',
                     WC_CONFIG.replace('CONFIG_WC=y\n', ''),
                     WC_CONFIG.replace('# CONFIG_TOYBOX_SUID is not set',
                                       'CONFIG_TOYBOX_SUID=y'),
                     WC_CONFIG + 'CONFIG_CAT=y\n', WC_CONFIG + 'CONFIG_TOYBOX_LIBZ=y\n'):
            with self.subTest(text=text), fixture('wc') as case:
                result = case.run('configure', changes={'RAW_CONFIG': text})
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual((case.source / '.config').read_text(), text)
                self.assertFalse(case.stage.exists())

    def test_wc_checks_table_then_stops_before_link_or_stage(self):
        with fixture('wc') as case:
            result = case.run('build', changes={'CC': str(case.tool),
                                                'TABLE': '\nAPPLET(wc)\n\n'})
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(b'BLOCKED: native', result.stderr)
            headers, cpp = case.events()
            self.assertEqual(headers['argv'], ['scripts/make.sh'])
            self.assertEqual(headers['environment']['NOBUILD'], '1')
            self.assertEqual(headers['environment']['GENDIR'], 'generated')
            self.assertEqual(cpp['argv'], ['-I.', '-E', '-P', '-x', 'c', '-'])
            self.assertEqual(case.run('stage-install').returncode, 2)
            self.assertFalse(case.stage.exists())

    def test_wc_rejects_other_tables_and_propagates_compiler_failure(self):
        for table, status in (('', 0), ('APPLET(toybox)\nAPPLET(wc)', 0),
                              ('APPLET(wc)\nAPPLET(wc)', 0), ('APPLET(wc)', 39)):
            with self.subTest(table=table, status=status), fixture('wc') as case:
                result = case.run('build', changes={'CC': str(case.tool),
                                  'TABLE': table, 'CPP_EXIT': str(status)})
                self.assertEqual(result.returncode, status or 1)
                self.assertNotIn(b'BLOCKED: native', result.stderr)
                self.assertFalse(case.stage.exists())

    def test_wc_rechecks_config_before_generation(self):
        with fixture('wc') as case:
            (case.source / '.config').write_text(WC_CONFIG)
            self.assertNotEqual(case.run('build').returncode, 0)
            self.assertEqual(case.events(), [])

    def test_missing_binding_cannot_reach_recording_tool(self):
        for package, omitted in (('dash', 'CC_FOR_BUILD'),
                                 ('wc', 'HOSTCC'),
                                 ('toybox', 'HOSTCC')):
            with self.subTest(package=package), fixture(package) as case:
                result = case.run('configure', omit=(omitted,))
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_tool_failure_is_preserved(self):
        for package in PACKAGES:
            for phase in ('configure', 'build'):
                with self.subTest(package=package, phase=phase):
                    with fixture(package) as case:
                        result = case.run(phase, changes={'FIXTURE_EXIT': '37'})
                        self.assertEqual(result.returncode, 37)
                        self.assertEqual(len(case.events()), 1)
                        self.assertFalse(case.stage.exists())

    def test_failed_dash_install_retains_partial_state_and_stops(self):
        with fixture('dash') as case:
            case.stage.mkdir(parents=True)
            partial = case.stage / 'partial'
            sentinel = case.root / 'unrelated'
            sentinel.write_bytes(b'keep')
            result = case.run('stage-install', changes={
                'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
            self.assertEqual(result.returncode, 37)
            event, = case.events()
            self.assertEqual(event['argv'][-1], 'install-exec')
            self.assertEqual(partial.read_bytes(), b'partial')
            self.assertEqual(sentinel.read_bytes(), b'keep')
            self.assertFalse((case.stage / 'usr/share/licenses').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
