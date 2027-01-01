# SPDX-License-Identifier: BSD-2-Clause
"""Read-only package authoring checks and synthetic manual staging."""
import hashlib
import itertools
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

from test_package_drafts import (NETTLE_HEADERS, NETTLE_METADATA, nettle_inputs, relp_inputs, gpg_error_inputs, bash_inputs, coreutils_inputs, logrotate_inputs, RUST_SEARCH_TOOLS, RUST_SEARCH_COMMANDS, RUST_SEARCH_FILES, RUST_SEARCH_NOTICES, RUST_TARGET, rust_search_inputs, GO_SHELL_TOOLS, GO_SHELL_FILES, go_shell_inputs, RHASH_SOURCES, RHASH_HEADERS, RHASH_OBJECTS, rhash_inputs, PYTHON_INPUTS, PYTHON_MODULES, PYTHON_INPUT_FILES, PYTHON_INPUT_NOTICES, PYTHON_INPUT_READMES, PYTHON_INPUT_EMPTY, PYTHON_INPUT_PREFIX, PYTHON_INPUT_NESTED, python_input_sources, HARDWARE_DATA, HARDWARE_FILES, TIMEZONE_DATA, DATA_INPUT_FILES, DATA_INPUT_NOTICES, DATA_INPUT_SUBDIR, data_input_sources, ENCODING_LIBS, ENCODING_ARCHIVES, ENCODING_SOURCE, ENCODING_CONFIG, CBOR_HEADERS, CBOR_NOTICES, CBOR_OFF, encoding_lib_inputs, STATIC_DEV, STATIC_DEV_ARCHIVES, STATIC_DEV_SOURCE, STATIC_DEV_CONFIG, static_dev_inputs, SHELL_SCRIPTS, ZSH_COMPLETIONS, SCRIPT_NOTICES, shell_script_inputs, CALCULATORS, CALC_GENERATED, CALC_INPUTS, CALC_MACROS, calculator_inputs, TERMINAL_DEPS, terminal_dependency_inputs, FILE_ADMIN, FILE_COMMANDS, FILE_HEADERS, FILE_CONFIG, FILE_NOTICES, file_admin_inputs, LOG_LIBS, LOG_ARCHIVES, LOG_CONFIG, LOG_HEADERS, LOG_BOOTSTRAP, LOG_GENERATED, log_library_inputs, BSD_LIBS, BSD_ARCHIVES, MD_HEADERS, MD_HELPERS, BSD_CONFIG, BSD_HEADERS, BSD_OPTIONAL_HEADERS, BSD_CDEFS, bsd_library_inputs, CLI_LIBS, CLI_CONFIG, CLI_HEADERS, CLI_READMES, CLI_ARCHIVES, cli_library_inputs, WEB_LIBS, WEB_CONFIG, WEB_NOTICES, PSL_DATA, XSLT_HEADERS, web_library_inputs, IDN_LIBS, IDN_CONFIG, IDN_TABLES, IDN_DATA, IDN_NOTICES, idn_inputs, UNICODE_LIBS, UNICODE_ARCHIVES, UNICODE_CONFIG, UNICODE_TOP_HEADERS, UNICODE_SUB_HEADERS, UNICODE_SOURCE_HEADERS, UNICODE_NOTICES, unicode_library_inputs, ARITHMETIC_LIBS, ARITHMETIC_ARCHIVES, ARITHMETIC_CONFIG, ARITHMETIC_HEADERS, ARITHMETIC_NOTICES, arithmetic_library_inputs, PYTHON_LIBS, PYTHON_ARCHIVES, PYTHON_CONFIG, python_library_inputs, EVENT_HEADERS, INET_NOTICE,
                                 DEV_LIBS, DEV_ARCHIVES, DEV_GENERATED, DEV_DOCS, XML_HEADERS, dev_inputs, HTTP_LIBS, HTTP_ARCHIVES, HTTP_HEADERS, HTTP_VERSION, http_inputs, TERMINAL_TOOLS, terminal_inputs, SHELL_TOOLS, shell_inputs, DATA_LIBS, DATA_HEADERS, DATA_NOTICES,
                                 GENERATORS, GENERATOR_SUPPORT, generator_inputs,
                                 BUILD_TOOLS, BUILD_FILES, STAGE_FILES, builder_inputs,
                                 ARCHIVES, archive_inputs, BZIP2_UNITS, COMPRESSION, PACKAGES, ROOT, ZSTD_UNITS,
                                 SOURCE_COMMANDS, SOURCE_TOOLS, cli_inputs, compression_inputs,
                                 TEXT_TOOLS, TREE_UNITS, fixture, source_tool_inputs, text_tool_inputs)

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

    def test_x11_sources(self):
        for package, setting in [('desktop/xorg-server', 'Xvfb'), ('desktop/xtrans', 'UNIXCONN')]:
            plan = self.plan(package)
            self.assertEqual(plan['modification'], 'vanilla')
            self.assertEqual(plan['selection']['fixed'], [setting])
            self.assertEqual(list(plan['selection']['inputs']), ['source.kv'])
            self.assertEqual(plan['selection']['patches'], [])
            self.command(package, '--use=+nvdriver', code=64)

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
            if (name in BUILD_TOOLS or name in ARCHIVES or name in TEXT_TOOLS or name in SOURCE_TOOLS
                    or name in WEB_LIBS or name in IDN_LIBS or name in UNICODE_LIBS or name in ARITHMETIC_LIBS or name in PYTHON_LIBS or name in SHELL_TOOLS or name in DEV_LIBS or name in HTTP_LIBS or name in TERMINAL_TOOLS or name in COMPRESSION or name in ('lz4', 'xxhash')):
                self.assertEqual(selected['environment']['ORIGINS_DOCS'], 'yes')
            elif name in RUST_SEARCH_TOOLS or name in GO_SHELL_TOOLS or name in PYTHON_INPUTS or name in DATA_INPUT_FILES or name in ENCODING_LIBS or name == 'gdbm' or name in SHELL_SCRIPTS or name in CALCULATORS or name in TERMINAL_DEPS or name in FILE_ADMIN or name in LOG_LIBS or name in BSD_LIBS or name in CLI_LIBS or name in DATA_LIBS or name in GENERATORS or name in ('make', 'dash', 'rhash', 'logrotate', 'coreutils', 'bash', 'libgpg-error', 'nettle', 'librelp'):
                self.assertEqual(selected['environment'], {'ORIGINS_DOCS': 'yes'})
            elif name == 'libb2':
                self.assertEqual(selected['options'], {})
                self.assertEqual(selected['environment'], {})
                self.assertEqual(selected['fixed'], ['libb2.a'])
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

    def test_cli_selections_drive_build_and_stage(self):
        for name, exe, flag, folder in [('lz4', 'lz4', 'threads', 'programs'),
                                        ('xxhash', 'xxhsum', 'dispatch', 'cli')]:
            pkg = 'base/' + name
            default = self.plan(pkg)
            self.assertEqual(default['selection']['options'], {'docs': 'yes', flag: 'no'})
            self.assertEqual(self.plan(pkg, '--profile', 'lean', '--use=+docs')['selection_sha256'],
                             default['selection_sha256'])
            for args, docs, enabled in [((), True, False), (('--profile', 'lean'), False, False),
                                        (('--use=+' + flag + ',-docs',), False, True),
                                        (('--profile', 'lean', '--use=+docs,+' + flag), True, True)]:
                plan = self.plan(pkg, *args)
                self.assertEqual(plan['base_sha256'], default['base_sha256'])
                self.assertEqual(plan['modification'], 'vanilla')
                self.assertEqual(plan['selection_sha256'] == default['selection_sha256'],
                                 docs and not enabled)
                env = plan['selection']['environment']
                self.assertEqual(env, {'ORIGINS_DOCS': 'yes' if docs else 'no',
                                       'ORIGINS_' + flag.upper(): 'yes' if enabled else 'no'})
                with self.subTest(name=name, args=args), fixture(name) as case:
                    expected_args = cli_inputs(case, enabled)
                    env = dict(env, CC=str(case.tool), FIXTURE_OUTPUT=exe)
                    for phase in ('patch', 'configure', 'build'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    event, = case.events()
                    self.assertEqual(event['cwd'], str(case.source))
                    argv = event['argv']
                    self.assertEqual(argv[-2:], ['-o', exe])
                    self.assertCountEqual(argv[:-2], expected_args)
                    sub = case.source / folder
                    (sub / 'COPYING').write_bytes(b'cli notice')
                    self.assertEqual((case.source / exe).read_bytes(), b'command')
                    notices = 'share/licenses/' + name + '/'
                    expected = {'bin/' + exe: b'command', notices + 'copying.txt': b'cli notice',
                                notices + 'license.txt': b'library'}
                    if name == 'lz4':
                        (case.source / 'lib/LICENSE').write_bytes(b'library')
                        expected[notices + 'overview.txt'] = (case.source / 'LICENSE').read_bytes()
                    else:
                        (case.source / 'LICENSE').write_bytes(b'library')
                    if docs:
                        (sub / (exe + '.1')).write_bytes(b'manual')
                        expected['share/man/man1/' + exe + '.1'] = b'manual'
                    run = case.run('stage-install', changes=env)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    root = case.stage / 'usr'
                    actual = {}
                    for path in root.rglob('*'):
                        self.assertFalse(path.is_symlink())
                        if path.is_file():
                            actual[str(path.relative_to(root))] = path.read_bytes()
                            self.assertEqual(path.stat().st_mode & 0o7777,
                                             0o755 if path.name == exe else 0o644)
                    self.assertEqual(actual, expected)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_cli_invalid_inputs_stop(self):
        for name, exe, flag, other, folder in [('lz4', 'lz4', 'threads', 'dispatch', 'programs'),
                                               ('xxhash', 'xxhsum', 'dispatch', 'threads', 'cli')]:
            for flags in ('+' + other, '+' + flag + ',-' + flag, '-licenses'):
                self.command('base/' + name, '--use=' + flags, code=64)
            with self.subTest(name=name), fixture(name) as case:
                cli_inputs(case, False)
                env = {'CC': str(case.tool), 'ORIGINS_DOCS': 'no'}
                self.assertNotEqual(case.run('build', omit=('CC',)).returncode, 0)
                for change in [{'CC': 'cc'}, {'ORIGINS_' + flag.upper(): 'auto'}]:
                    self.assertNotEqual(case.run('build', changes={**env, **change}).returncode, 0)
                output = case.source / exe
                output.symlink_to('absent')
                self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                self.assertEqual(case.events(), [])
                output.unlink()
                self.assertEqual(case.run('build', changes={**env, 'FIXTURE_EXIT': '7'}).returncode, 7)
                output.write_bytes(b'command')
                if name == 'lz4':
                    (case.source / 'lib/LICENSE').write_bytes(b'library')
                sub = case.source / folder
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                notice = sub / 'COPYING'
                notice.symlink_to('../LICENSE')
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                notice.unlink()
                notice.write_bytes(b'notice')
                for change in [{'STAGEDIR': str(case.root / 'other')}, {'ORIGINS_DOCS': 'auto'},
                               {'ORIGINS_DOCS': 'yes'}]:
                    self.assertNotEqual(case.run('stage-install', changes={**env, **change}).returncode, 0)
                self.assertFalse(case.stage.exists())
                case.stage.parent.mkdir(exist_ok=True)
                case.stage.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertFalse((case.source / 'usr').exists())

    def assert_payload(self, case, payload):
        root = case.stage / 'usr'
        actual = {}
        for path in root.rglob('*'):
            self.assertFalse(path.is_symlink())
            if path.is_file():
                key = str(path.relative_to(root))
                actual[key] = path.read_bytes()
                self.assertEqual(path.stat().st_mode & 0o7777,
                                 0o755 if key.startswith(('bin/', 'sbin/')) else 0o644)
        self.assertEqual(actual, payload)

    def test_generator_previews(self):
        self.check_tool_previews({'bison': {}, 'flex': {}, 'gperf': {}, 're2c': {}}, {})

    def generator_commands(self, case):
        name = case.package
        cfg = ['./configure', '--prefix=/usr', '--build=build-fixture', '--host=target-fixture']
        make = ['-j1', 'SHELL=' + str(case.tool)]
        if name == 'gperf':
            return [cfg, make + ['-C', 'lib', 'all'], make + ['-C', 'src', 'gperf']]
        cfg.append('--disable-dependency-tracking')
        if name == 'flex':
            return [cfg + ['--disable-nls', '--disable-bootstrap', '--disable-libfl'],
                    make + ['-C', 'src', 'flex']]
        if name == 'bison':
            return [cfg + ['--enable-cross-guesses=conservative', '--disable-nls', '--disable-yacc'],
                    make + ['-f', 'Makefile', '-f', '-', 'origins-bison-headers'],
                    make + ['src/bison'],
                    make + ['DESTDIR=' + str(case.stage), 'install-dist_pkgdataDATA',
                            'install-dist_skeletonsDATA', 'install-dist_m4sugarDATA',
                            'install-dist_xsltDATA']]
        disabled = ('libs docs syntax lexers parsers dlang golang haskell java js ocaml '
                    'python rust swift vlang zig').split()
        return [cfg + ['--disable-' + key for key in disabled], make + ['all']]

    def test_generator_phases(self):
        for name in GENERATORS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    generator_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                    events = case.events()
                    self.assertEqual([row['argv'] for row in events], self.generator_commands(case))
                    config = events[0]['environment']
                    if name == 'bison':
                        self.assertEqual(events[1]['stdin'],
                                         'origins-bison-headers: $(filter lib/%,$(BUILT_SOURCES))\n')
                    if name == 'flex':
                        for key in ('M4', 'ac_cv_path_M4', 'LEX', 'YACC'):
                            self.assertEqual(config[key], str(case.tool))
                    if name == 're2c':
                        self.assertIsNone(config['JAVA_HOME'])
                        self.assertEqual(config['PYTHON'], str(case.tool))
                    notice = 'LICENSE' if name == 're2c' else 'COPYING'
                    payload = {'bin/' + name: case.env['FIXTURE_BUILD_FILES'].encode(),
                               f'share/licenses/{name}/{notice.lower()}.txt': (case.source / notice).read_bytes()}
                    for item in GENERATOR_SUPPORT[name]:
                        dest = item
                        if name == 'flex':
                            dest = 'include/FlexLexer.h'
                        if name == 're2c':
                            dest = 'share/re2c/stdlib/' + item.split('/')[-1]
                        payload[dest] = item.encode()
                    if profile == 'default':
                        path = 'doc/' + name + '.1'
                        payload['share/man/man1/' + name + '.1'] = (('bootstrap/' if name == 're2c' else '') + path).encode()
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(case.events(), events)

    def test_generator_rejections(self):
        required = {'bison': ('M4', 'LEX', 'YACC', 'CXX'), 'flex': ('LEX', 'CC_FOR_BUILD', 'CXX'),
                    're2c': ('PYTHON', 'CXX'), 'gperf': ('CXX', 'CXXFLAGS')}
        for name, bindings in required.items():
            with self.subTest(name=name), fixture(name) as case:
                generator_inputs(case)
                for binding in bindings:
                    self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertEqual(case.run('configure').returncode, 0)
                output = case.source / case.env['FIXTURE_BUILD_FILES']
                output.symlink_to('missing')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(len(case.events()), 1)
                output.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                notice = case.source / ('LICENSE' if name == 're2c' else 'COPYING')
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse(case.stage.exists())
                notice.write_bytes(b'notice')
                if name == 'bison':
                    self.assertNotEqual(case.run('stage-install', changes={'FIXTURE_STAGE_FILES': 'share/bison/README.md'}).returncode, 0)
                    self.assertTrue(case.stage.exists())
                elif name == 'gperf':
                    case.stage.mkdir(parents=True)
                else:
                    (case.source / GENERATOR_SUPPORT[name][-1]).unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.stage / 'usr/bin' / name).exists())

    def test_build_tool_previews(self):
        self.check_tool_previews({'pkgconf': {}, 'ninja': {'pselect': 'no'},
                                  'autoconf': {}, 'automake': {}, 'libtool': {}},
                                 {'autoconf': ['autoconf', 'autoheader', 'autom4te', 'autoreconf',
                                               'autoscan', 'autoupdate', 'ifnames'],
                                  'automake': ['automake', 'aclocal'],
                                  'libtool': ['libtool', 'libtoolize']})

    def builder_commands(self, case, env):
        name = case.package
        if name == 'ninja':
            build = str(case.source.parent / 'build')
            force = 'ON' if env['ORIGINS_PSELECT'] == 'yes' else 'OFF'
            return [['-S', '.', '-B', build, '-G', 'Unix Makefiles',
                     '-DCMAKE_MAKE_PROGRAM=' + str(case.tool),
                     '-DCMAKE_TOOLCHAIN_FILE=' + case.env['CMAKE_TOOLCHAIN_FILE'],
                     '-DCMAKE_INSTALL_PREFIX=/usr', '-DBUILD_TESTING=OFF',
                     '-DFETCHCONTENT_FULLY_DISCONNECTED=ON', '-DRE2C:FILEPATH=OFF',
                     '-DNINJA_BUILD_BINARY=ON', '-DNINJA_FORCE_PSELECT:BOOL=' + force],
                    ['--build', build, '--parallel', '1', '--target', 'ninja']]
        configure = ['./configure', '--prefix=/usr', '--build=build-fixture', '--host=target-fixture']
        if name == 'pkgconf':
            configure += ['--disable-dependency-tracking', '--enable-static', '--disable-shared',
                          '--with-pkg-config-dir=/usr/lib/pkgconfig:/usr/share/pkgconfig',
                          '--with-system-libdir=/usr/lib', '--with-system-includedir=/usr/include',
                          '--with-personality-dir=/usr/share/pkgconfig/personality.d']
            return [configure, ['-j1', 'pkgconf']]
        shell = 'SHELL=' + str(case.tool)
        build = ['-j1', shell, *BUILD_FILES[name].split()]
        if name == 'libtool':
            configure += ['--disable-dependency-tracking', '--enable-cross-guesses=conservative',
                          '--disable-ltdl-install']
            build = ['-j1', 'libtool', 'libtoolize']
            install = 'bin_SCRIPTS=libtool install-binSCRIPTS install-data-local'
        elif name == 'autoconf':
            install = ('install-binSCRIPTS install-dist_autoconflibDATA install-dist_autotestlibDATA '
                       'install-dist_buildauxDATA install-dist_m4sugarlibDATA install-dist_perllibDATA '
                       'install-nodist_autoconflibDATA install-nodist_autoscanlibDATA '
                       'install-nodist_autotestlibDATA install-nodist_m4sugarlibDATA '
                       'install-nodist_pkgdataDATA install-pkgdataDATA install-data-hook')
        else:
            install = ('install-exec-am install-dist_amDATA install-dist_automake_acDATA '
                       'install-dist_automake_internal_acDATA install-dist_perllibDATA '
                       'install-dist_pkgvdataDATA install-dist_scriptDATA install-dist_system_acDATA '
                       'install-nodist_perllibDATA install-data-hook')
        return [configure, build, ['-j1', shell, 'DESTDIR=' + str(case.stage), *install.split()]]

    def test_build_tool_phases(self):
        notices = {'pkgconf': ['AUTHORS'], 'ninja': [], 'autoconf': ['COPYINGv3', 'COPYING.EXCEPTION'],
                   'automake': ['lib/COPYING'], 'libtool': ['libltdl/COPYING.LIB']}
        for name in BUILD_TOOLS:
            profiles = [(), ('--profile', 'lean')]
            if name == 'ninja':
                profiles += [('--use=+pselect',), ('--use=+pselect,-docs',)]
            for args in profiles:
                with self.subTest(name=name, args=args), fixture(name) as case:
                    builder_inputs(case)
                    env = self.plan('base/' + name, *args)['selection']['environment']
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    commands = self.builder_commands(case, env)
                    self.assertEqual([e['argv'] for e in case.events()], commands)
                    root = case.stage / 'usr'
                    if name in STAGE_FILES:
                        for path in STAGE_FILES[name].split():
                            self.assertEqual((root / path).read_bytes(), path.encode())
                    else:
                        self.assertEqual((root / 'bin' / name).read_bytes(), name.encode())
                    self.assertEqual(sorted(p.name for p in (root / 'bin').iterdir()),
                                     sorted(p[4:] for p in STAGE_FILES.get(name, 'bin/' + name).split()
                                            if p.startswith('bin/')))
                    for item in ['COPYING', *notices[name]]:
                        filename = 'lib-copying' if item == 'lib/COPYING' else item.split('/')[-1].lower()
                        path = root / 'share/licenses' / name / (filename + '.txt')
                        self.assertEqual(path.read_bytes(), (case.source / item).read_bytes())
                        self.assertEqual(path.stat().st_mode & 0o7777, 0o644)
                    manuals = {}
                    for folder, dest in [('doc', 'info' if name == 'automake' else 'man/man1'),
                                         ('man', 'man/man1')]:
                        for path in (case.source / folder).glob('*'):
                            if name == 'ninja':
                                dest = 'doc/ninja'
                            manuals['share/' + dest + '/' + path.name] = path.read_bytes()
                    actual = {str(p.relative_to(root)): p.read_bytes()
                              for folder in ('man', 'info', 'doc')
                              for p in (root / 'share' / folder).rglob('*') if p.is_file()}
                    self.assertEqual(actual, manuals if env['ORIGINS_DOCS'] == 'yes' else {})
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(commands))

    def test_build_tool_rejections(self):
        bindings = {'pkgconf': 'CC', 'ninja': 'CMAKE_TOOLCHAIN_FILE', 'autoconf': 'M4',
                    'automake': 'AUTOM4TE', 'libtool': 'SED'}
        for name, binding in bindings.items():
            with self.subTest(name=name), fixture(name) as case:
                builder_inputs(case)
                self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertEqual(case.run('configure').returncode, 0)
                if name == 'ninja':
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    self.assertEqual(case.run('build', changes={'ORIGINS_PSELECT': 'yes'}).returncode, 64)
                self.assertEqual(case.run('build').returncode, 0)
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(len(case.events()), 2)
                notice = case.source / 'COPYING'
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse(case.stage.exists())
                if name in STAGE_FILES:
                    notice.write_bytes(b'notice')
                    self.assertNotEqual(case.run('stage-install', changes={'FIXTURE_STAGE_FILES': 'bin/one'}).returncode, 0)
                    self.assertTrue((case.stage / 'usr/bin/one').is_file())
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertEqual(len(case.events()), 3)

    def shell_commands(self, case, env):
        if case.package == 'oniguruma':
            return self.archive_commands(case, env)
        configure = ['./configure', '--prefix=/usr', '--build=build-fixture',
                     '--host=target-fixture', '--disable-dependency-tracking']
        make = ['-j1', 'SHELL=' + str(case.tool)]
        if case.package == 'time':
            return [configure + ['--enable-cross-guesses=conservative'], make + ['INFO_DEPS=', 'all']]
        if case.package == 'which':
            return [configure + ['--disable-maintainer-mode', '--disable-libcwd'], make + ['which']]
        return [configure + ['--disable-maintainer-mode', '--disable-docs', '--enable-static',
                             '--disable-shared', '--no-recursion', '--enable-decnum=' + env['ORIGINS_DECNUM'],
                             '--with-oniguruma=' + case.env['ONIG_PREFIX']],
                make + ['src/builtin.inc', 'src/config_opts.inc', 'src/version.h'], make + ['jq']]

    def test_shell_tool_phases(self):
        docs = {'time': ('doc/time.info', 'info/time.info'), 'which': ('which.1', 'man/man1/which.1'),
                'jq': ('jq.1', 'man/man1/jq.1'), 'oniguruma': ('README.md', 'doc/oniguruma/README.md')}
        for name in SHELL_TOOLS:
            for profile, flag in itertools.product(('default', 'lean'), ('+decnum', '-decnum') if name == 'jq' else ('',)):
                with self.subTest(name=name, profile=profile, flag=flag), fixture(name) as case:
                    shell_inputs(case)
                    args = ['--use=' + flag] if flag else []
                    env = self.plan('base/' + name, '--profile', profile, *args)['selection']['environment']
                    manual, dest = docs[name]
                    if profile == 'lean':
                        (case.source / manual).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    payload = {f'share/licenses/{name}/copying.txt': b'COPYING'}
                    if name == 'jq':
                        for notice in ('copying.txt', 'authors.txt'):
                            payload['share/licenses/jq/oniguruma-' + notice] = ('share/licenses/oniguruma/' + notice).encode()
                    else:
                        payload[f'share/licenses/{name}/authors.txt'] = b'AUTHORS'
                    if name == 'oniguruma':
                        payload.update({'lib/libonig.a': b'oniguruma', 'include/oniguruma.h': b'src/oniguruma.h',
                                        'include/oniggnu.h': b'src/oniggnu.h'})
                    else:
                        payload['bin/' + name] = b'src/time' if name == 'time' else name.encode()
                    if profile == 'default':
                        payload['share/' + dest] = manual.encode()
                    self.assert_payload(case, payload)
                    for phase in ('stage-install', 'build'):
                        self.assertNotEqual(case.run(phase, changes=env).returncode, 0)
                    self.assertEqual([e['argv'] for e in case.events()], self.shell_commands(case, env))

    def test_shell_tool_rejections(self):
        for name, binding in [('time', 'CC'), ('which', 'CXX'), ('jq', 'ONIG_PREFIX'),
                              ('oniguruma', 'CMAKE_TOOLCHAIN_FILE')]:
            with self.subTest(name=name), fixture(name) as case:
                shell_inputs(case)
                self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                if name == 'jq':
                    self.assertEqual(case.run('configure', changes={'ORIGINS_DECNUM': 'auto'}).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                if name in ('jq', 'which'):
                    path = case.source / ('Makefile' if name == 'jq' else 'config.h')
                    original = path.read_text()
                    path.write_text(original.replace('#SUBDIRS', 'SUBDIRS').replace('XMALLOC 1', 'XMALLOC 0'))
                    self.assertEqual(case.run('build').returncode, 64)
                    path.write_text(original)
                if name == 'jq':
                    self.assertEqual(case.run('build', changes={'ORIGINS_DECNUM': 'no'}).returncode, 64)
                self.assertEqual(len(case.events()), 1)
                self.assertEqual(case.run('build').returncode, 0)
                (case.source / 'COPYING').unlink()
                self.assertEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 64)
                self.assertFalse(case.stage.exists())
                (case.source / 'COPYING').write_bytes(b'COPYING')
                if name == 'jq':
                    notice = case.root / 'onig/share/licenses/oniguruma/copying.txt'
                    notice.unlink()
                    self.assertEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 64)
                    self.assertFalse(case.stage.exists())
                    notice.write_bytes(b'restored')
                case.stage.mkdir(parents=True)
                partial = case.stage / 'partial'
                partial.write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual(partial.read_bytes(), b'preserve')
                self.assertFalse((case.stage / 'usr').exists())

    def terminal_commands(self, case):
        configure = ['./configure', '--prefix=/usr', '--build=build-fixture', '--host=target-fixture']
        make = ['-j1', 'SHELL=' + str(case.tool)]
        hostcc = case.env['CC_FOR_BUILD']
        if case.package == 'zsh':
            return [configure + ['--disable-dynamic', '--enable-multibyte', '--with-term-lib=tinfo',
                                 '--disable-pcre', '--disable-gdbm', '--disable-cap', '--enable-etcdir=no'],
                    make + ['-C', 'Src', 'bin']]
        if case.package == 'mawk':
            return [configure + ['--with-builtin-regex', '--with-build-cc=' + hostcc,
                                 '--with-build-cflags=-Og', '--with-build-cppflags=-Igenerator only'],
                    make + ['BUILD_CC=' + hostcc, 'mawk']]
        return [configure + ['--disable-widec', '--with-normal', '--without-shared', '--without-debug',
                             '--with-termlib=tinfo', '--without-progs', '--without-tests', '--without-cxx',
                             '--without-cxx-binding', '--without-ada', '--disable-termcap',
                             '--disable-home-terminfo', '--without-manpages', '--disable-db-install',
                             '--with-terminfo-dirs=/usr/share/terminfo',
                             '--with-default-terminfo-dir=/usr/share/terminfo',
                             '--with-build-cc=' + hostcc, '--with-build-cpp=' + hostcc,
                             '--with-build-cflags=-Og', '--with-build-cppflags=-Ibuild only',
                             '--with-build-ldflags=', '--with-build-libs='],
                make + ['sources'], ['-j1', '-C', 'ncurses', 'SHELL=' + str(case.tool), '../lib/libtinfo.a'],
                ['-x', '-e', 'dumb,vt100,xterm-256color', '-o', str(case.root / 'work/terminfo'),
                 'misc/terminfo.src']]

    def test_terminal_command_phases(self):
        for name in ('zsh', 'mawk'):
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    terminal_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    manual = 'Doc/zsh.1' if name == 'zsh' else 'man/mawk.1'
                    if profile == 'lean':
                        (case.source / manual).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                    notice = 'LICENCE' if name == 'zsh' else 'COPYING'
                    notice_dest = 'licence.txt' if name == 'zsh' else 'copying.txt'
                    payload = {f'bin/{name}': b'Src/zsh' if name == 'zsh' else b'mawk',
                               f'share/licenses/{name}/{notice_dest}': notice.encode()}
                    if name == 'zsh':
                        payload['share/licenses/zsh/ncurses-copying.txt'] = b'share/licenses/ncurses/copying.txt'
                    if profile == 'default':
                        payload[f'share/man/man1/{name}.1'] = manual.encode()
                    self.assert_payload(case, payload)
                    self.assertEqual([e['argv'] for e in case.events()], self.terminal_commands(case))
                    configure = case.events()[0]['environment']
                    if name == 'zsh':
                        self.assertEqual(configure['CPPFLAGS'], '-I' + case.env['TINFO_PREFIX'] + '/include')
                        self.assertEqual(configure['LIBS'], case.env['TINFO_PREFIX'] + '/lib/libtinfo.a')
                    else:
                        self.assertEqual(configure['YACC'], 'false')
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)

    def test_terminal_command_rejections(self):
        for name, binding in (('zsh', 'TINFO_PREFIX'), ('mawk', 'CC_FOR_BUILD')):
            with self.subTest(name=name), fixture(name) as case:
                terminal_inputs(case)
                self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                if name == 'mawk':
                    self.assertNotEqual(case.run('configure', changes={'CC_FOR_BUILD': case.env['CC']}).returncode, 0)
                self.assertNotEqual(case.run('configure', changes={'HOST_TRIPLE': case.env['BUILD_TRIPLE']}).returncode, 0)
                self.assertEqual(case.events(), [])
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                if name == 'zsh':
                    config = case.source / 'config.h'
                    text = config.read_text()
                    config.write_text(text.replace('MULTIBYTE_SUPPORT 1', 'MULTIBYTE_SUPPORT 0'))
                    self.assertNotEqual(case.run('build').returncode, 0)
                    config.write_text(text)
                    defs = case.source / 'Config/defs.mk'
                    original = defs.read_bytes()
                    for data in (b'LIBS = -ltinfo\n', b'OTHER = absent\n'):
                        defs.write_bytes(data)
                        self.assertNotEqual(case.run('build').returncode, 0)
                    defs.write_bytes(original)
                output = case.source / ('Src/zsh' if name == 'zsh' else 'mawk')
                output.symlink_to('absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(len(case.events()), 1)
                output.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                notice = case.source / ('LICENCE' if name == 'zsh' else 'COPYING')
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse(case.stage.exists())
                notice.write_bytes(b'restored')
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertFalse((case.stage / 'usr').exists())

    def test_ncurses_phases(self):
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('ncurses') as case:
                terminal_inputs(case)
                env = self.plan('base/ncurses', '--profile', profile)['selection']['environment']
                self.assertEqual(env['ORIGINS_TERMINFO'], 'yes')
                if profile == 'lean':
                    (case.source / 'INSTALL').unlink()
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                payload = {'lib/libtinfo.a': b'lib/libtinfo.a', 'share/licenses/ncurses/copying.txt': b'COPYING'}
                for name in ('curses.h', 'term.h', 'termcap.h', 'unctrl.h', 'ncurses_dll.h'):
                    payload['include/' + name] = ('include/' + name).encode()
                for name in ('d/dumb', 'v/vt100', 'x/xterm-256color'):
                    payload['share/terminfo/' + name] = name.encode()
                if profile == 'default':
                    payload['share/doc/ncurses/INSTALL'] = b'INSTALL'
                self.assert_payload(case, payload)
                self.assertEqual([e['argv'] for e in case.events()], self.terminal_commands(case))
                self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_ncurses_rejections(self):
        with fixture('ncurses') as case:
            terminal_inputs(case)
            for binding in ('BUILD_CPP', 'HOSTCC', 'BUILD_CFLAGS'):
                self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
            self.assertEqual(case.run('configure', changes={'ORIGINS_TERMINFO': 'auto'}).returncode, 64)
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            self.assertNotEqual(case.run('configure').returncode, 0)
            self.assertNotEqual(case.run('build', omit=('TIC',)).returncode, 0)
            self.assertEqual(len(case.events()), 1)
            self.assertEqual(case.run('build').returncode, 0)
            term = case.root / 'work/terminfo/d/dumb'
            term.unlink()
            term.symlink_to('missing')
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse(case.stage.exists())
            term.unlink()
            term.write_bytes(b'd/dumb')
            notice = case.source / 'COPYING'
            notice.unlink()
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse(case.stage.exists())
            notice.write_bytes(b'COPYING')
            case.stage.mkdir(parents=True)
            (case.stage / 'partial').write_bytes(b'preserve')
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_ncurses_without_terminfo(self):
        with fixture('ncurses') as case:
            terminal_inputs(case)
            env = self.plan('base/ncurses', '--use=-terminfo,-docs')['selection']['environment']
            for phase in ('configure', 'build', 'stage-install'):
                result = case.run(phase, changes=env, omit=('TIC',))
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((case.stage / 'usr/share/terminfo').exists())
            self.assertFalse((case.stage / 'usr/share/doc').exists())
            self.assertFalse((case.root / 'work/terminfo').exists())
            self.assertEqual([event['argv'] for event in case.events()], self.terminal_commands(case)[:-1])

    def test_ncurses_tic_failure(self):
        with fixture('ncurses') as case:
            terminal_inputs(case)
            self.assertEqual(case.run('configure').returncode, 0)
            self.assertEqual(case.run('build', changes={'FIXTURE_TIC_EXIT': '37'}).returncode, 37)
            self.assertEqual(len(case.events()), 4)
            self.assertTrue((case.source / 'lib/libtinfo.a').is_file())
            self.assertFalse((case.root / 'work/terminfo').exists())
            self.assertFalse(case.stage.exists())

    def test_terminal_tool_previews(self):
        for name in TERMINAL_TOOLS:
            with self.subTest(name=name):
                default = self.plan('base/' + name)
                extra = {'terminfo': 'yes'} if name == 'ncurses' else {}
                self.assertEqual(default['selection']['options'], {'docs': 'yes', **extra})
                lean = self.plan('base/' + name, '--profile', 'lean')
                self.assertEqual(lean['selection']['environment'],
                                 {'ORIGINS_DOCS': 'no', **({'ORIGINS_TERMINFO': 'yes'} if extra else {})})
                self.assertEqual(default['base_sha256'], lean['base_sha256'])
                self.assertEqual(default['selection']['fixed'],
                                 {'ncurses': ['libtinfo.a', 'term.h'], 'zsh': ['zsh', 'external-libtinfo'],
                                  'mawk': ['mawk']}[name])
                for flag in ('+threads', '-licenses', '+docs,-docs'):
                    self.command('base/' + name, '--use=' + flag, code=64)

    def test_shell_tool_previews(self):
        self.check_tool_previews({'time': {}, 'which': {}, 'oniguruma': {}, 'jq': {'decnum': 'yes'}},
                                 {'oniguruma': ['libonig.a', 'oniguruma.h', 'oniggnu.h'],
                                  'jq': ['jq', 'external-oniguruma']})

    def encoding_lib_commands(self, case):
        build = str(case.source.parent / 'build')
        if case.package == 'libtasn1':
            common = ['SHELL=' + case.env['BUILD_SHELL'], 'SED=' + case.env['SED']]
            return [[str(case.source / 'configure'), '--prefix=/usr', '--libdir=/usr/lib',
                     '--build=build-fixture', '--host=target-fixture', '--disable-shared',
                     '--enable-static', '--disable-doc', '--disable-gcc-warnings'],
                    ['-j1', '-C', 'lib/gl', *common, 'all'],
                    ['-j1', '-C', 'lib', '-o', 'ASN1.c', *common, 'libtasn1.la']]
        return [['-S', '.', '-B', build, '-G', 'Ninja',
                 '-DCMAKE_TOOLCHAIN_FILE:FILEPATH=' + case.env['CMAKE_TOOLCHAIN_FILE'],
                 '-DCMAKE_MAKE_PROGRAM:FILEPATH=' + case.env['NINJA'],
                 '-DCMAKE_ARCHIVE_OUTPUT_DIRECTORY:PATH=' + build + '/out',
                 '-DCMAKE_INSTALL_PREFIX=/usr', '-DCMAKE_BUILD_TYPE:STRING=Release', '-DCMAKE_C_STANDARD:STRING=99',
                 *['-D' + key + ':BOOL=OFF' for key in CBOR_OFF],
                 '-DFETCHCONTENT_FULLY_DISCONNECTED:BOOL=ON', '-DFETCHCONTENT_UPDATES_DISCONNECTED:BOOL=ON',
                 '-DDPKG_CMD:STRING=OFF'],
                ['--build', build, '--parallel', '1', '--target', 'cbor']]

    def encoding_lib_payload(self, case, docs):
        name = case.package
        if name == 'libtasn1':
            payload = {'lib/libtasn1.a': b'lib/.libs/libtasn1.a',
                       'include/libtasn1.h': b'lib/includes/libtasn1.h'}
            payload.update({'share/licenses/libtasn1/' + f: f.encode() for f in ('COPYING', 'COPYING.LESSERv2')})
            readme = 'README'
        else:
            payload = {'lib/libcbor.a': b'libcbor',
                       'include/cbor/configuration.h': b'target header',
                       'include/cbor/cbor_export.h': b'target header'}
            payload.update({'include/' + h: ('src/' + h).encode() for h in CBOR_HEADERS})
            payload.update({'share/licenses/libcbor/' + f: f.encode() for f in CBOR_NOTICES})
            readme = 'README.md'
        if docs:
            payload['share/doc/' + name + '/' + readme] = readme.encode()
        return payload

    def test_encoding_lib_previews(self):
        self.check_tool_previews({name: {} for name in ENCODING_LIBS},
                                 {name: [ENCODING_ARCHIVES[name]] for name in ENCODING_LIBS})
        for name in ENCODING_LIBS:
            for flag in ('+shared', '+tests', '+native', '-licenses'):
                self.command('base/' + name, '--use=' + flag, code=64)

    def test_encoding_lib_phases(self):
        for name in ENCODING_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    encoding_lib_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / ('README' if name == 'libtasn1' else 'README.md')).unlink()
                    original = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes={**env, 'LIBS': '-lambient', 'CONFIG_SITE': '/ambient',
                                                         'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient'})
                        self.assertEqual(result.returncode, 0, result.stderr)
                    self.assert_payload(case, self.encoding_lib_payload(case, profile == 'default'))
                    self.assertEqual(original, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.encoding_lib_commands(case))
                    cwd = str(case.source.parent / 'build') if name == 'libtasn1' else str(case.source)
                    self.assertEqual([e['cwd'] for e in events], [cwd] * len(events))
                    if name == 'libtasn1':
                        for event in events:
                            for key, value in [('CONFIG_SITE', '/dev/null'), ('CONFIG_SHELL', case.env['BUILD_SHELL']),
                                               ('SED', case.env['SED']), ('LIBS', ''), ('MAKEFLAGS', ''), ('MFLAGS', ''), ('YACC', 'false')]:
                                self.assertEqual(event['environment'][key], value)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(case.events(), events)

    def test_encoding_lib_rejections(self):
        for name in ENCODING_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                encoding_lib_inputs(case)
                bindings = ('BUILD_SHELL', 'SED', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE') if name == 'libtasn1' else ('CMAKE', 'NINJA', 'CMAKE_TOOLCHAIN_FILE')
                for key in bindings:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for key in bindings:
                    if key not in ('CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE'):
                        self.assertEqual(case.run('configure', changes={key: 'relative'}).returncode, 64)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                if name == 'libtasn1':
                    self.assertEqual(case.run('configure', changes={'HOST_TRIPLE': 'build-fixture'}).returncode, 64)
                    gitdir = case.source / '.git'
                    gitdir.mkdir()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    gitdir.rmdir()
                for relative in (['configure'] if name == 'libtasn1' else []) + ENCODING_SOURCE[name]:
                    path = case.source / relative
                    data = path.read_bytes()
                    for invalid in ('missing', 'empty', 'symlink'):
                        if path.exists():
                            path.unlink()
                        if invalid == 'empty':
                            path.write_bytes(b'')
                        elif invalid == 'symlink':
                            path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertEqual(case.events(), [])
                    path.unlink()
                    path.write_bytes(data)
                build = case.source.parent / 'build'
                build.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                build.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                tool = 'MAKE' if name == 'libtasn1' else 'CMAKE'
                self.assertNotEqual(case.run('build', omit=(tool,)).returncode, 0)
                self.assertEqual(case.run('build', changes={tool: 'relative'}).returncode, 64)
                for relative in ENCODING_CONFIG[name]:
                    path = build / relative
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                if name == 'libtasn1':
                    config = build / 'lib/Makefile'
                    old = config.read_bytes()
                    for a,b in [(b'LIBS = ', b'LIBS = -lambient '), (b'SED = ', b'SED = /ambient '), (b'YACC = false', b'YACC = bison')]:
                        config.write_bytes(old.replace(a,b))
                        self.assertNotEqual(case.run('build').returncode, 0)
                    config.write_bytes(old)
                else:
                    config = build / 'CMakeCache.txt'
                    old = config.read_bytes()
                    for a,b in [(b'WITH_TESTS:BOOL=OFF', b'WITH_TESTS:BOOL=ON'),
                                (b'DPKG_CMD:STRING=OFF', b'DPKG_CMD:STRING=/ambient'),
                                (b'CMAKE_MAKE_PROGRAM:FILEPATH=', b'CMAKE_MAKE_PROGRAM:FILEPATH=/ambient')]:
                        config.write_bytes(old.replace(a,b))
                        self.assertNotEqual(case.run('build').returncode, 0)
                    config.write_bytes(old)
                self.assertEqual(len(case.events()), 1)
                output = build / ('lib/.libs' if name == 'libtasn1' else 'out')
                output.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                output.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [build / p for p in ENCODING_CONFIG[name]]
                required += [build / ('lib/.libs/libtasn1.a' if name == 'libtasn1' else 'out/libcbor.a')]
                required += [case.source / p for p in (['COPYING', 'COPYING.LESSERv2'] if name == 'libtasn1' else CBOR_NOTICES)]
                required += [case.source / p for p in ENCODING_SOURCE[name]]
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                readme = case.source / ('README' if name == 'libtasn1' else 'README.md')
                readme.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                env = {'ORIGINS_DOCS': 'no'}
                self.assertNotEqual(case.run('stage-install', changes={**env, 'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_encoding_lib_failures(self):
        for name in ENCODING_LIBS:
            if name == 'libtasn1':
                generated = ENCODING_CONFIG[name]
            else:
                generated = ['cbor/configuration.h', 'src/cbor/cbor_export.h']
            for missing in generated:
                with self.subTest(name=name, missing=missing), fixture(name) as case:
                    encoding_lib_inputs(case)
                    self.assertNotEqual(case.run('configure', changes={'FIXTURE_OMIT_OUTPUT': missing}).returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                    self.assertFalse(case.stage.exists())
            with self.subTest(name=name, missing='archive'), fixture(name) as case:
                encoding_lib_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                archive = 'lib/.libs/libtasn1.a' if name == 'libtasn1' else 'libcbor.a'
                self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': archive}).returncode, 0)
                self.assertFalse(case.stage.exists())
            for phase in ('configure', 'build', 'stage-install'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    encoding_lib_inputs(case)
                    if phase != 'configure':
                        self.assertEqual(case.run('configure').returncode, 0)
                    if phase == 'stage-install':
                        self.assertEqual(case.run('build').returncode, 0)
                        tools = case.root / 'tools'
                        tools.mkdir()
                        copy = tools / 'cp'
                        copy.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n')
                        copy.chmod(0o700)
                        changes = {'PATH': str(tools) + ':' + case.env['PATH']}
                    else:
                        changes = {'FIXTURE_EXIT': '37'}
                    result = case.run(phase, changes=changes)
                    self.assertEqual(result.returncode, 37, result.stderr)
                    if phase == 'stage-install':
                        self.assertEqual((case.stage / 'usr/lib' / ENCODING_ARCHIVES[name]).read_bytes(), b'partial')
                    else:
                        self.assertFalse(case.stage.exists())

    def static_dev_commands(self, case):
        flags = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture',
                 '--host=target-fixture', '--disable-shared', '--enable-static']
        flags += (['--disable-nls', '--without-readline', '--disable-libgdbm-compat',
                   '--disable-crash-tolerance', '--disable-memory-mapped-io'] if case.package == 'gdbm' else
                  ['--disable-native', '--disable-fat', '--disable-openmp'])
        target = 'libgdbm.la' if case.package == 'gdbm' else 'libb2.la'
        return [[str(case.source / 'configure'), *flags],
                ['-j1', '-C', 'src', 'SHELL=' + case.env['BUILD_SHELL'],
                 'SED=' + case.env['SED'], target]]

    def test_rust_search_previews(self):
        self.check_tool_previews({name: {} for name in RUST_SEARCH_TOOLS}, RUST_SEARCH_COMMANDS)
        for name in RUST_SEARCH_TOOLS:
            for flag in ('+network', '+tests', '+completions', '+pcre2', '+strip', '+native'):
                self.command('base/' + name, '--use=' + flag, code=64)

    def test_rust_search_phases(self):
        unset = ('CARGO_BUILD_TARGET', 'CARGO_BUILD_TARGET_DIR', 'CARGO_BUILD_BUILD_DIR',
                 'CARGO_BUILD_RUSTC_WRAPPER', 'RUSTC_WRAPPER', 'RUSTC_WORKSPACE_WRAPPER',
                 'RUSTFLAGS', 'CARGO_ENCODED_RUSTFLAGS')
        overrides = {'bat': ('BAT_ASSETS_GEN_DIR', 'PROJECT_NAME', 'PROJECT_EXECUTABLE'),
                     'hyperfine': ('SHELL_COMPLETIONS_DIR',),
                     'procs': ('COMPLETION_PATH', 'MAN_PATH'),
                     'bottom': ('BTM_GENERATE', 'COMPLETION_DIR', 'MANPAGE_DIR',
                                'BTM_BUILD_RELEASE_CALLER', 'GITHUB_SHA', 'NIGHTLY_VERSION'),
                     'ripgrep': ('RIPGREP_BUILD_GIT_HASH',), 'fd': ('RIPGREP_BUILD_GIT_HASH',)}
        for name in RUST_SEARCH_TOOLS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    rust_search_inputs(case)
                    work = case.source.parent
                    build = work / 'build'
                    command, = RUST_SEARCH_COMMANDS[name]
                    expected = {'CARGO_HOME': str(work / 'cargo-home'),
                                'CARGO_NET_OFFLINE': 'true', 'CARGO_INCREMENTAL': '0',
                                'CARGO_TARGET_DIR': str(build), **dict.fromkeys(unset + overrides.get(name, ()))}
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    env.update(dict.fromkeys(expected, 'ambient-override'))
                    if profile == 'lean':
                        (case.source / 'README.md').unlink()
                    original = {path: path.read_bytes() for path in case.source.rglob('*') if path.is_file()}
                    for phase in ('patch', 'configure'):
                        result = case.run(phase, changes=env, omit=('CARGO',))
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(case.events(), [])
                        self.assertFalse(build.exists())
                    result = case.run('build', changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    event, = case.events()
                    self.assertEqual(event['argv'], ['build', '--frozen', '--offline', '--release',
                                     '--jobs', '1', '--target', RUST_TARGET, '--target-dir', str(build),
                                     '--package', {'fd': 'fd-find', 'dust': 'du-dust'}.get(name, name),
                                     '--bin', command])
                    cwd = build / 'source' if name == 'dust' else case.source
                    self.assertEqual(event['cwd'], str(cwd))
                    if name == 'dust':
                        for path, data in original.items():
                            relative = path.relative_to(case.source)
                            generated = relative.as_posix() in ('completions/dust.bash', 'man-page/dust.1')
                            self.assertEqual((cwd / relative).read_bytes(), b'generated' if generated else data)
                    self.assertEqual({key: event['environment'][key] for key in expected}, expected)
                    result = case.run('stage-install', changes=env, omit=('CARGO',))
                    self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {'bin/' + command: b'rust command',
                               'share/licenses/' + name + '/dependencies.txt': b'owner dependency notices'}
                    payload.update({'share/licenses/' + name + '/' + notice: notice.encode()
                                    for notice in RUST_SEARCH_NOTICES[name]})
                    if profile == 'default':
                        payload['share/doc/' + name + '/README.md'] = b'README.md'
                    self.assert_payload(case, payload)
                    for path, data in original.items():
                        self.assertEqual(path.read_bytes(), data)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(case.events(), [event])

    def test_rust_search_rejections(self):
        for name in RUST_SEARCH_TOOLS:
            with self.subTest(name=name), fixture(name) as case:
                rust_search_inputs(case)
                work = case.source.parent
                build = work / 'build'
                required = [case.source / item for item in
                            ['Cargo.toml', 'Cargo.lock', 'README.md',
                             *RUST_SEARCH_FILES[name], *RUST_SEARCH_NOTICES[name]]]
                required.append(work / 'notices.txt')
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    for kind in ('missing', 'empty', 'symlink'):
                        if kind == 'empty':
                            path.write_bytes(b'')
                        elif kind == 'symlink':
                            path.symlink_to(case.source / 'LICENSE')
                        with self.subTest(input=path.name, kind=kind):
                            self.assertNotEqual(case.run('configure').returncode, 0)
                            self.assertFalse(build.exists())
                        if kind != 'missing':
                            path.unlink()
                    path.write_bytes(data)
                home = work / 'cargo-home'
                home.rmdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                home.symlink_to(case.source)
                self.assertNotEqual(case.run('build').returncode, 0)
                home.unlink()
                home.mkdir()
                self.assertNotEqual(case.run('build', omit=('CARGO',)).returncode, 0)
                for changes in ({'CARGO': 'cargo'}, {'CARGO': '/missing/cargo'},
                                {'ORIGINS_DOCS': 'auto'}, {'WRKDIR': str(work) + '/../work'}):
                    self.assertNotEqual(case.run('build', changes=changes).returncode, 0)
                case.tool.chmod(0o600)
                self.assertNotEqual(case.run('build').returncode, 0)
                case.tool.chmod(0o700)
                parents = {parent for path in required for parent in path.parents
                           if parent.is_relative_to(work)}
                for path in sorted(parents):
                    held = path.with_name(path.name + '-held')
                    path.rename(held)
                    path.symlink_to(held)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                    held.rename(path)
                for kind in ('directory', 'regular', 'dangling'):
                    if kind == 'directory':
                        build.mkdir()
                    elif kind == 'regular':
                        build.write_bytes(b'preserve')
                    else:
                        build.symlink_to('absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    if kind == 'directory':
                        build.rmdir()
                    else:
                        self.assertTrue(build.is_symlink() if kind == 'dangling' else build.read_bytes() == b'preserve')
                        build.unlink()
                self.assertEqual(case.events(), [])
                output = build / RUST_TARGET / 'release' / RUST_SEARCH_COMMANDS[name][0]
                output.parent.mkdir(parents=True)
                for kind in ('missing', 'empty', 'symlink'):
                    if kind == 'empty':
                        output.write_bytes(b'')
                    elif kind == 'symlink':
                        output.symlink_to(case.source / 'LICENSE')
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    if kind != 'missing':
                        output.unlink()
                output.write_bytes(b'rust command')
                for path in (build, build / RUST_TARGET, output.parent):
                    held = path.with_name(path.name + '-held')
                    path.rename(held)
                    path.symlink_to(held)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.unlink()
                    held.rename(path)
                for path in [case.source / item for item in RUST_SEARCH_NOTICES[name]] + [work / 'notices.txt', case.source / 'README.md']:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.symlink_to(output)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                for kind in ('directory', 'regular', 'dangling'):
                    case.stage.parent.mkdir(exist_ok=True)
                    if kind == 'directory':
                        case.stage.mkdir()
                        (case.stage / 'partial').write_bytes(b'preserve')
                    elif kind == 'regular':
                        case.stage.write_bytes(b'preserve')
                    else:
                        case.stage.symlink_to('absent')
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    if kind == 'directory':
                        self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                        (case.stage / 'partial').unlink()
                        case.stage.rmdir()
                    else:
                        self.assertTrue(case.stage.is_symlink() if kind == 'dangling' else case.stage.read_bytes() == b'preserve')
                        case.stage.unlink()
                self.assertEqual(case.events(), [])

    def test_rust_search_failures(self):
        for name in RUST_SEARCH_TOOLS:
            for failure in ('tool', 'missing-output', 'cp', 'chmod'):
                with self.subTest(name=name, failure=failure), fixture(name) as case:
                    rust_search_inputs(case)
                    build = case.source.parent / 'build'
                    output = build / RUST_TARGET / 'release' / RUST_SEARCH_COMMANDS[name][0]
                    sentinel = case.root / 'unrelated'
                    sentinel.write_bytes(b'keep')
                    if failure in ('tool', 'missing-output'):
                        partial = build / 'partial'
                        env = ({'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)} if failure == 'tool'
                               else {'FIXTURE_OMIT_OUTPUT': str(output)})
                        result = case.run('build', changes=env)
                        if failure == 'tool':
                            self.assertEqual(result.returncode, 37, result.stderr)
                            self.assertEqual(partial.read_bytes(), b'partial')
                        else:
                            self.assertNotEqual(result.returncode, 0)
                            self.assertFalse(output.exists())
                        self.assertFalse(case.stage.exists())
                    else:
                        result = case.run('build')
                        self.assertEqual(result.returncode, 0, result.stderr)
                        tools = case.root / 'tools'
                        tools.mkdir()
                        tool = tools / failure
                        tool.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n' if failure == 'cp' else
                                        '#!/bin/sh\nexit 37\n')
                        tool.chmod(0o700)
                        result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
                        self.assertEqual(result.returncode, 37, result.stderr)
                        partials = [path for path in case.stage.rglob('*') if path.is_file()]
                        self.assertTrue(partials)
                        if failure == 'cp':
                            self.assertEqual([path.read_bytes() for path in partials], [b'partial'])
                    self.assertEqual(sentinel.read_bytes(), b'keep')
                    events = case.events()
                    self.assertEqual(len(events), 1)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(case.events(), events)

    def test_go_shell_previews(self):
        self.check_tool_previews({name: {} for name in GO_SHELL_TOOLS}, {})
        for name in GO_SHELL_TOOLS:
            for flag in ('+cgo', '+network', '+tests', '+completions', '+shell-integration', '+strip'):
                self.command('base/' + name, '--use=' + flag, code=64)

    def test_go_shell_phases(self):
        expected_env = {'GOOS': 'aether', 'GOARCH': 'amd64', 'GOENV': 'off',
                        'GOWORK': 'off', 'GOTOOLCHAIN': 'local', 'GOPROXY': 'off',
                        'GOVCS': '*:off', 'GOFLAGS': '', 'CGO_ENABLED': '0',
                        'GONOPROXY': 'none', 'GOPRIVATE': '', 'GOCACHEPROG': None,
                        'GOSUMDB': None, 'GONOSUMDB': None}
        for name in GO_SHELL_TOOLS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    go_shell_inputs(case)
                    work = case.source.parent
                    build = work / 'build'
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    expected = {**expected_env, 'GOMODCACHE': str(work / 'modules'),
                                'GOCACHE': str(build / 'cache'), 'GOTMPDIR': str(build / 'tmp')}
                    env.update({key: 'ambient-override' for key in expected})
                    if profile == 'lean':
                        (case.source / 'README.md').unlink()
                    original = {path: path.read_bytes() for path in case.source.rglob('*') if path.is_file()}
                    for phase in ('patch', 'configure'):
                        result = case.run(phase, changes=env, omit=('GO',))
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(case.events(), [])
                        self.assertFalse(build.exists())
                    result = case.run('build', changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    event, = case.events()
                    args = ['build', '-mod=readonly', '-trimpath', '-buildvcs=false', '-p=1']
                    if name == 'fzf':
                        args += ['-ldflags', '-X main.version=0.74.3 -X main.revision=']
                    elif name == 'duf':
                        args += ['-ldflags', '-X main.Version=0.9.1 -X main.CommitSHA=']
                    elif name == 'rclone':
                        args += ['-ldflags', '-X github.com/rclone/rclone/fs.Version=v1.76.1']
                    args += ['-o', str(build / name), './cmd/shfmt' if name == 'shfmt' else '.']
                    self.assertEqual(event['argv'], args)
                    self.assertEqual(event['cwd'], str(case.source))
                    self.assertEqual({key: event['environment'][key] for key in expected}, expected)
                    self.assertTrue((build / 'cache').is_dir())
                    self.assertTrue((build / 'tmp').is_dir())
                    result = case.run('stage-install', changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {'bin/' + name: b'go command',
                               'share/licenses/' + name + '/license.txt': b'COPYING' if name == 'rclone' else b'LICENSE',
                               'share/licenses/' + name + '/dependencies.txt': b'owner dependency notices'}
                    if profile == 'default':
                        payload['share/doc/' + name + '/README.md'] = b'README.md'
                    self.assert_payload(case, payload)
                    for path, data in original.items():
                        self.assertEqual(path.read_bytes(), data)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(case.events(), [event])

    def test_go_shell_rejections(self):
        for name in GO_SHELL_TOOLS:
            with self.subTest(name=name), fixture(name) as case:
                go_shell_inputs(case)
                work = case.source.parent
                build = work / 'build'
                main = GO_SHELL_FILES[name][0]
                license_file = 'COPYING' if name == 'rclone' else 'LICENSE'
                required = ['go.mod', 'go.sum', license_file, 'README.md', *GO_SHELL_FILES[name]]
                for item in required:
                    path = case.source / item
                    data = path.read_bytes()
                    path.unlink()
                    with self.subTest(missing=item):
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertFalse(build.exists())
                    path.write_bytes(data)
                for path in (case.source / main, work / 'notices.txt'):
                    data = path.read_bytes()
                    path.write_bytes(b'')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                    path.symlink_to(case.source / license_file)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                notices = work / 'notices.txt'
                data = notices.read_bytes()
                notices.unlink()
                self.assertNotEqual(case.run('configure').returncode, 0)
                notices.write_bytes(data)
                modules = work / 'modules'
                modules.rmdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                modules.symlink_to(case.source)
                self.assertNotEqual(case.run('build').returncode, 0)
                modules.unlink()
                modules.mkdir()
                self.assertNotEqual(case.run('build', omit=('GO',)).returncode, 0)
                for changes in ({'GO': 'go'}, {'GO': '/missing/go'}, {'ORIGINS_DOCS': 'auto'},
                                {'WRKDIR': str(work) + '/../work'}):
                    self.assertNotEqual(case.run('build', changes=changes).returncode, 0)
                case.tool.chmod(0o600)
                self.assertNotEqual(case.run('build').returncode, 0)
                case.tool.chmod(0o700)
                for kind in ('directory', 'regular', 'dangling'):
                    if kind == 'directory':
                        build.mkdir()
                    elif kind == 'regular':
                        build.write_bytes(b'preserve')
                    else:
                        build.symlink_to('absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    if kind == 'directory':
                        build.rmdir()
                    else:
                        self.assertTrue(build.is_symlink() if kind == 'dangling' else build.read_bytes() == b'preserve')
                        build.unlink()
                if name == 'direnv':
                    version = case.source / 'version.txt'
                    for invalid in (b'2.38.1\n', b'2.38.2', b'2.38.2\nextra'):
                        version.write_bytes(invalid)
                        self.assertNotEqual(case.run('build').returncode, 0)
                        self.assertFalse(build.exists())
                    version.write_bytes(b'2.38.2\n')
                if name == 'rclone':
                    version = case.source / 'VERSION'
                    version.write_bytes(b'v1.76.1')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    version.write_bytes(b'v1.76.1\n')
                    for directory in ('backend/s3/provider', 'docs/data/backends'):
                        item = case.source / directory / '0.yaml'
                        item.unlink()
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        item.symlink_to(version)
                        self.assertNotEqual(case.run('build').returncode, 0)
                        item.unlink()
                        item.write_bytes(b'yaml')
                parents = {parent for item in required for parent in (case.source / item).parents
                           if parent.is_relative_to(case.source)}
                if name == 'rclone':
                    parents.update(case.source / path for path in ('backend/s3', 'docs/data/backends'))
                if name in ('duf', 'rclone'):
                    parents.add(work)
                for nested in sorted(parents):
                    held = nested.with_name(nested.name + '-held')
                    nested.rename(held)
                    nested.symlink_to(held)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    nested.unlink()
                    held.rename(nested)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())
                build.mkdir()
                output = build / name
                for kind in ('missing', 'empty', 'symlink'):
                    if kind == 'empty':
                        output.write_bytes(b'')
                    elif kind == 'symlink':
                        output.symlink_to(case.source / license_file)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    if kind != 'missing':
                        output.unlink()
                output.write_bytes(b'go command')
                for path in (case.source / license_file, work / 'notices.txt', case.source / 'README.md'):
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.symlink_to(output)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(case.events(), [])

    def test_go_shell_failures(self):
        for name in GO_SHELL_TOOLS:
            for failure in ('tool', 'missing-output', 'cp', 'chmod'):
                with self.subTest(name=name, failure=failure), fixture(name) as case:
                    go_shell_inputs(case)
                    output = case.source.parent / 'build' / name
                    sentinel = case.root / 'unrelated'
                    sentinel.write_bytes(b'keep')
                    if failure in ('tool', 'missing-output'):
                        env = ({'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(output)} if failure == 'tool'
                               else {'FIXTURE_OMIT_OUTPUT': str(output)})
                        result = case.run('build', changes=env)
                        if failure == 'tool':
                            self.assertEqual(result.returncode, 37, result.stderr)
                            self.assertEqual(output.read_bytes(), b'partial')
                        else:
                            self.assertNotEqual(result.returncode, 0)
                            self.assertFalse(output.exists())
                        self.assertFalse(case.stage.exists())
                    else:
                        result = case.run('build')
                        self.assertEqual(result.returncode, 0, result.stderr)
                        tools = case.root / 'tools'
                        tools.mkdir()
                        tool = tools / failure
                        tool.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n' if failure == 'cp' else
                                        '#!/bin/sh\nexit 37\n')
                        tool.chmod(0o700)
                        result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
                        self.assertEqual(result.returncode, 37, result.stderr)
                        partials = [path for path in case.stage.rglob('*') if path.is_file()]
                        self.assertTrue(partials)
                        if failure == 'cp':
                            self.assertEqual([path.read_bytes() for path in partials], [b'partial'])
                    self.assertEqual(sentinel.read_bytes(), b'keep')
                    events = case.events()
                    self.assertEqual(len(events), 1)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(case.events(), events)

    def test_rhash_previews(self):
        self.check_tool_previews({'rhash': {}}, {'rhash': ['librhash.a']})
        for flag in ('+cli', '+bindings', '+shared', '+openssl', '+sha-ni', '+native', '+tests'):
            self.command('base/rhash', '--use=' + flag, code=64)

    def test_rhash_phases(self):
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('rhash') as case:
                rhash_inputs(case)
                env = self.plan('base/rhash', '--profile', profile)['selection']['environment']
                library = case.source / 'librhash'
                if profile == 'lean':
                    (case.source / 'README.md').unlink()
                original = {path: path.read_bytes() for path in case.source.rglob('*') if path.is_file()}
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    if phase in ('patch', 'configure'):
                        self.assertEqual(case.events(), [])
                commands = [(['-DRHASH_XVERSION=0x01040700'] if name == 'rhash.c' else []) +
                            ['-c', name, '-o', obj] for name, obj in zip(RHASH_SOURCES, RHASH_OBJECTS)]
                commands.append(['rcs', 'librhash.a', *RHASH_OBJECTS])
                events = case.events()
                self.assertEqual([event['argv'] for event in events], commands)
                self.assertEqual([event['cwd'] for event in events], [str(library)] * 34)
                payload = {'lib/librhash.a': b'rhash archive', 'include/rhash.h': b'rhash.h',
                           'include/rhash_torrent.h': b'rhash_torrent.h',
                           'share/licenses/rhash/copying.txt': b'root COPYING'}
                if profile == 'default':
                    payload['share/doc/rhash/README.md'] = b'root README.md'
                self.assert_payload(case, payload)
                for path, data in original.items():
                    self.assertEqual(path.read_bytes(), data)
                self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertEqual(case.events(), events)

    def test_rhash_rejections(self):
        with fixture('rhash') as case:
            rhash_inputs(case)
            library = case.source / 'librhash'
            for name in [RHASH_SOURCES[0], RHASH_SOURCES[-1], RHASH_HEADERS[0], RHASH_HEADERS[-1]]:
                path = library / name
                data = path.read_bytes()
                path.unlink()
                for kind in ('missing', 'empty', 'symlink'):
                    with self.subTest(input=name, kind=kind):
                        if kind == 'empty':
                            path.write_bytes(b'')
                        elif kind == 'symlink':
                            path.symlink_to(case.source / 'COPYING')
                        self.assertNotEqual(case.run('build').returncode, 0)
                        if kind != 'missing':
                            path.unlink()
                path.write_bytes(data)
            for name in [RHASH_OBJECTS[0], RHASH_OBJECTS[-1], 'librhash.a']:
                path = library / name
                for kind in ('regular', 'dangling'):
                    if kind == 'regular':
                        path.write_bytes(b'preserve')
                    else:
                        path.symlink_to('absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertTrue(path.is_symlink() if kind == 'dangling' else path.read_bytes() == b'preserve')
                    path.unlink()
            for key in ('CC', 'AR'):
                self.assertNotEqual(case.run('build', omit=(key,)).returncode, 0)
                self.assertNotEqual(case.run('build', changes={key: 'relative'}).returncode, 0)
            for changes in ({'WRKDIR': str(case.root) + '/work/../work'}, {'ORIGINS_DOCS': 'auto'}):
                self.assertNotEqual(case.run('build', changes=changes).returncode, 0)
            library.rename(case.source / 'actual')
            library.symlink_to('actual')
            self.assertNotEqual(case.run('build').returncode, 0)
            library.unlink()
            (case.source / 'actual').rename(library)
            for name in RHASH_OBJECTS + ['librhash.a']:
                (library / name).write_bytes(b'synthetic output')
            required = [library / name for name in [RHASH_OBJECTS[0], RHASH_OBJECTS[-1], 'librhash.a', 'rhash.h', 'rhash_torrent.h']]
            for path in required + [case.source / 'COPYING', case.source / 'README.md']:
                data = path.read_bytes()
                path.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.symlink_to(case.source / 'LICENSE')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                path.write_bytes(data)
            self.assertFalse(case.stage.exists())
            self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
            case.stage.parent.symlink_to(case.source)
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            case.stage.parent.unlink()
            case.stage.mkdir(parents=True)
            (case.stage / 'partial').write_bytes(b'preserve')
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
            self.assertEqual(case.events(), [])

    def test_rhash_failures(self):
        for target, count in (('rhash.c', 4), ('librhash.a', 34)):
            with self.subTest(target=target), fixture('rhash') as case:
                rhash_inputs(case)
                partial = case.source / 'librhash' / ('rhash.o' if target == 'rhash.c' else 'librhash.a')
                result = case.run('build', changes={'FIXTURE_FAIL_TARGET': target, 'FIXTURE_PARTIAL': str(partial)})
                self.assertEqual(result.returncode, 37, result.stderr)
                self.assertEqual(partial.read_bytes(), b'partial')
                self.assertEqual(len(case.events()), count)
                events = case.events()
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(case.events(), events)
                self.assertFalse(case.stage.exists())
        with fixture('rhash') as case:
            rhash_inputs(case)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'algorithms.o'}).returncode, 0)
            self.assertEqual(len(case.events()), 1)
            self.assertFalse(case.stage.exists())

    def test_static_dev_previews(self):
        self.check_tool_previews({'gdbm': {}}, {'gdbm': ['libgdbm.a']})
        default = self.plan('base/libb2')
        self.assertEqual(default['selection']['fixed'], ['libb2.a'])
        self.assertEqual(default['selection']['options'], {})
        self.assertEqual(default['selection']['environment'], {})
        self.assertEqual(default['selection'], self.plan('base/libb2', '--profile', 'lean')['selection'])
        self.assertEqual(default['modification'], 'vanilla')
        self.assertEqual(default['source']['verification_result'], 'defer')
        self.assertEqual(default['selection']['patches'], [])
        for use in ('+docs', '-docs', '+native', '+fat', '+openmp', '-licenses'):
            self.command('base/libb2', '--use=' + use, code=64)

    def test_static_dev_phases(self):
        for name in STATIC_DEV:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    static_dev_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if name == 'gdbm' and profile == 'lean':
                        (case.source / 'README').unlink()
                    source = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'LIBS': '-lambient',
                                         'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient',
                                         'ax_cv_check_cflags___O3': 'yes', 'ax_cv_have_ssse3_ext': 'yes'})
                        self.assertEqual(result.returncode, 0, result.stderr)
                    archive = STATIC_DEV_ARCHIVES[name]
                    payload = {'lib/' + archive: ('src/.libs/' + archive).encode(),
                               f'share/licenses/{name}/COPYING': b'COPYING'}
                    header = 'gdbm.h' if name == 'gdbm' else 'blake2.h'
                    payload['include/' + header] = ('src/' + header).encode()
                    if name == 'gdbm' and profile == 'default':
                        payload['share/doc/gdbm/README'] = b'README'
                    self.assert_payload(case, payload)
                    self.assertEqual(source, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.static_dev_commands(case))
                    self.assertEqual([e['cwd'] for e in events], [str(case.source.parent / 'build')] * 2)
                    for event in events:
                        record = event['environment']
                        for key, value in [('CONFIG_SITE', '/dev/null'), ('CONFIG_SHELL', case.env['BUILD_SHELL']),
                                           ('SED', case.env['SED']), ('LIBS', ''), ('MAKEFLAGS', ''), ('MFLAGS', '')]:
                            self.assertEqual(record[key], value)
                        if name == 'libb2':
                            self.assertEqual(record['ax_cv_check_cflags___O3'], 'no')
                            self.assertEqual(record['ax_cv_have_ssse3_ext'], 'no')
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(case.events(), events)

    def test_static_dev_rejections(self):
        for name in STATIC_DEV:
            with self.subTest(name=name), fixture(name) as case:
                static_dev_inputs(case)
                for key in ('BUILD_SHELL', 'SED', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE'):
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for key in ('BUILD_SHELL', 'SED', 'CC', 'AR', 'RANLIB'):
                    self.assertEqual(case.run('configure', changes={key: 'relative'}).returncode, 64)
                self.assertEqual(case.run('configure', changes={'HOST_TRIPLE': 'build-fixture'}).returncode, 64)
                if name == 'gdbm':
                    self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                for relative in ['configure'] + STATIC_DEV_SOURCE[name]:
                    path = case.source / relative
                    data = path.read_bytes()
                    for invalid in ('missing', 'empty', 'symlink'):
                        if path.exists():
                            path.unlink()
                        if invalid == 'empty':
                            path.write_bytes(b'')
                        elif invalid == 'symlink':
                            path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertEqual(case.events(), [])
                    path.unlink()
                    path.write_bytes(data)
                build = case.source.parent / 'build'
                build.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                build.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                makefile = build / 'src/Makefile'
                original = makefile.read_bytes()
                mutations = [(b'LIBS = ', b'LIBS = -lambient '), (b'SED = ', b'SED = /ambient ')]
                mutations += ([(b'LTLIBINTL = ', b'LTLIBINTL = -lintl'), (b'LTRT = ', b'LTRT = -lrt')] if name == 'gdbm' else
                              [(b'OPENMP_CFLAGS = ', b'OPENMP_CFLAGS = -fopenmp '),
                               (b'CFLAGS = ', b'CFLAGS = -march=native '),
                               (b'libb2_la_SOURCES = blake2s-ref.c', b'libb2_la_SOURCES = blake2s.c')])
                for old, new in mutations:
                    self.assertIn(old, original)
                    makefile.write_bytes(original.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                makefile.write_bytes(original)
                self.assertNotEqual(case.run('build', omit=('MAKE',)).returncode, 0)
                self.assertEqual(case.run('build', changes={'MAKE': 'relative'}).returncode, 64)
                self.assertEqual(len(case.events()), 1)
                for relative in STATIC_DEV_CONFIG[name]:
                    path = build / relative
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                libdir = build / 'src/.libs'
                libdir.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                libdir.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [build / p for p in STATIC_DEV_CONFIG[name]] + [libdir / STATIC_DEV_ARCHIVES[name], case.source / 'COPYING']
                required += [case.source / p for p in STATIC_DEV_SOURCE[name]]
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                if name == 'gdbm':
                    (case.source / 'README').unlink()
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                stage_env = {'ORIGINS_DOCS': 'no'}
                self.assertNotEqual(case.run('stage-install', changes={**stage_env, 'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes=stage_env).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes=stage_env).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_static_dev_failures(self):
        for name in STATIC_DEV:
            for missing in STATIC_DEV_CONFIG[name]:
                with self.subTest(name=name, missing=missing), fixture(name) as case:
                    static_dev_inputs(case)
                    self.assertNotEqual(case.run('configure', changes={'FIXTURE_OMIT_OUTPUT': missing}).returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                    self.assertFalse(case.stage.exists())
            with self.subTest(name=name, missing='archive'), fixture(name) as case:
                static_dev_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                missing = 'src/.libs/' + STATIC_DEV_ARCHIVES[name]
                self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': missing}).returncode, 0)
                self.assertEqual(len(case.events()), 2)
                self.assertFalse(case.stage.exists())
            for phase in ('configure', 'build', 'stage-install'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    static_dev_inputs(case)
                    if phase != 'configure':
                        self.assertEqual(case.run('configure').returncode, 0)
                    if phase == 'stage-install':
                        self.assertEqual(case.run('build').returncode, 0)
                        tools = case.root / 'tools'
                        tools.mkdir()
                        copy = tools / 'cp'
                        copy.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n')
                        copy.chmod(0o700)
                        changes = {'PATH': str(tools) + ':' + case.env['PATH']}
                    else:
                        changes = {'FIXTURE_EXIT': '37'}
                    result = case.run(phase, changes=changes)
                    self.assertEqual(result.returncode, 37, result.stderr)
                    if phase == 'stage-install':
                        partial = case.stage / ('usr/lib/' + STATIC_DEV_ARCHIVES[name])
                        self.assertEqual(partial.read_bytes(), b'partial')
                    else:
                        self.assertFalse(case.stage.exists())

    def test_python_input_previews(self):
        self.check_tool_previews({name: {} for name in PYTHON_INPUTS},
                                 {name: ['setuptools', '_distutils_hack'] if name == 'python-setuptools' else [module]
                                  for name, module in PYTHON_MODULES.items()})
        for name in PYTHON_INPUTS:
            for flag in ('+wheel', '+bytecode', '+network', '+site-packages', '+tests'):
                self.command('base/' + name, '--use=' + flag, code=64)

    def test_python_input_phases(self):
        for name, module in PYTHON_MODULES.items():
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    python_input_sources(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / PYTHON_INPUT_READMES[name]).unlink()
                    original = {str(p.relative_to(case.source)): p.read_bytes()
                                for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env,
                                          omit=('MAKE', 'BUILD_SHELL', 'CC', 'CXX', 'AR', 'RANLIB', 'SED',
                                                'PYTHON', 'BUILD_TRIPLE', 'HOST_TRIPLE'))
                        self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {str(Path('share/origins/python', module, f)):
                               original[str(Path(PYTHON_INPUT_PREFIX[name], f))]
                               for f in PYTHON_INPUT_FILES[name]}
                    payload.update({'share/licenses/' + name + '/' + f: original[f]
                                    for f in PYTHON_INPUT_NOTICES[name]})
                    if profile == 'default':
                        readme = PYTHON_INPUT_READMES[name]
                        payload['share/doc/' + name + '/' + readme] = original[readme]
                    self.assert_payload(case, payload)
                    self.assertEqual({p.name for p in case.stage.iterdir()}, {'usr'})
                    self.assertEqual(original, {str(p.relative_to(case.source)): p.read_bytes()
                                               for p in case.source.rglob('*') if p.is_file()})
                    self.assertEqual(case.events(), [])
                    self.assertFalse((case.source.parent / 'build').exists())
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assert_payload(case, payload)
                    self.assertEqual(case.events(), [])

    def test_python_input_rejections(self):
        for name, module in PYTHON_MODULES.items():
            with self.subTest(name=name), fixture(name) as case:
                python_input_sources(case)
                for phase in ('configure', 'build', 'stage-install'):
                    self.assertEqual(case.run(phase, changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                files = PYTHON_INPUT_FILES[name]
                if name == 'meson':
                    # Exercise each data-file kind and all required empty files without
                    # multiplying four invalid forms across every Python module.
                    files = ['mesonmain.py'] + [f for f in files if not f.endswith('.py')] + PYTHON_INPUT_EMPTY[name]
                if name == 'python-setuptools':
                    # Sample module, schema, template, spaced and bundled notice paths.
                    files = ['_distutils_hack/override.py', 'setuptools/build_meta.py',
                             'setuptools/config/setuptools.schema.json',
                             'setuptools/script (dev).tmpl',
                             'setuptools/_vendor/jaraco/text/Lorem ipsum.txt',
                             'setuptools/_vendor/packaging-26.3.dist-info/licenses/LICENSE',
                             'setuptools/_vendor/autocommand-2.2.2.dist-info/REQUESTED',
                             'setuptools/compat/__init__.py',
                             'setuptools/_vendor/packaging/py.typed']
                files = [str(Path(PYTHON_INPUT_PREFIX[name], f)) for f in files]
                empty = {str(Path(PYTHON_INPUT_PREFIX[name], f)) for f in PYTHON_INPUT_EMPTY[name]}
                for relative in files + PYTHON_INPUT_NOTICES[name] + [PYTHON_INPUT_READMES[name]]:
                    path = case.source / relative
                    data = path.read_bytes()
                    for invalid in ('missing', 'size', 'symlink', 'directory'):
                        path.unlink()
                        if invalid == 'size':
                            path.write_bytes(b'nonempty' if relative in empty else b'')
                        elif invalid == 'symlink':
                            path.symlink_to(case.source / 'absent')
                        elif invalid == 'directory':
                            path.mkdir()
                        for phase in ('configure', 'build', 'stage-install'):
                            self.assertNotEqual(case.run(phase).returncode, 0, (relative, invalid, phase))
                        self.assertFalse(case.stage.exists())
                        if invalid == 'directory':
                            path.rmdir()
                        elif invalid != 'missing':
                            path.unlink()
                        path.write_bytes(data)
                for relative in PYTHON_INPUT_NESTED[name]:
                    path = case.source / relative
                    saved = case.root / 'saved-directory'
                    path.rename(saved)
                    path.symlink_to(saved, target_is_directory=True)
                    for phase in ('configure', 'build', 'stage-install'):
                        self.assertNotEqual(case.run(phase).returncode, 0, (relative, phase))
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    saved.rename(path)
                notice = case.source / PYTHON_INPUT_NOTICES[name][0]
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                notice.write_bytes(b'restored notice')
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.parent.mkdir()
                case.stage.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.unlink()
                case.stage.mkdir()
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(case.events(), [])

    def test_python_input_failures(self):
        for name in PYTHON_INPUTS:
            for operation in ('cp', 'chmod'):
                with self.subTest(name=name, operation=operation), fixture(name) as case:
                    python_input_sources(case)
                    tools = case.root / 'tools'
                    tools.mkdir()
                    tool = tools / operation
                    tool.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n' if operation == 'cp' else
                                    '#!/bin/sh\nexit 37\n')
                    tool.chmod(0o700)
                    result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
                    self.assertEqual(result.returncode, 37, result.stderr)
                    partials = [p for p in case.stage.rglob('*') if p.is_file()]
                    self.assertEqual(len(partials), 1)
                    if operation == 'cp':
                        self.assertEqual(partials[0].read_bytes(), b'partial')
                    else:
                        self.assertIn(partials[0].read_bytes(),
                                      [p.read_bytes() for p in case.source.rglob('*') if p.is_file()])
                    self.assertEqual(case.events(), [])

    def test_hardware_data_previews(self):
        self.check_data_input_previews(HARDWARE_DATA, HARDWARE_FILES,
                                       ('+updates', '+tools', '+daemon', '+network', '+hardware'))

    def test_hardware_data_phases(self):
        self.check_data_input_phases(HARDWARE_DATA)

    def test_hardware_data_rejections(self):
        self.check_data_input_rejections(HARDWARE_DATA)

    def test_hardware_data_failures(self):
        self.check_data_input_failures(HARDWARE_DATA)

    def test_timezone_input_previews(self):
        self.check_data_input_previews(TIMEZONE_DATA, {'tzcode': ['zic-source'], 'tzdata': ['zone-rules']},
                                       ('+leaps', '+backzone', '+tools', '+default-zone', '+network'))
        for name in TIMEZONE_DATA:
            metadata = (ROOT / 'packages/base' / name / '2026f/package.mk.in').read_text().splitlines()
            for line in ('PKGNAME := ' + name, 'PKGVERSION := 2026f',
                         'DISTNAME := ' + name + '2026f.tar.gz',
                         'DISTFILE = $(DISTDIR)/$(DISTNAME)'):
                self.assertIn(line, metadata)

    def test_timezone_input_phases(self):
        self.check_data_input_phases(TIMEZONE_DATA)

    def test_timezone_input_rejections(self):
        self.check_data_input_rejections(TIMEZONE_DATA)

    def test_timezone_input_failures(self):
        self.check_data_input_failures(TIMEZONE_DATA)

    def check_data_input_previews(self, packages, outputs, flags):
        self.check_tool_previews({name: {} for name in packages}, outputs)
        for name in packages:
            for flag in flags:
                self.command('base/' + name, '--use=' + flag, code=64)

    def check_data_input_phases(self, packages):
        for name in packages:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    data_input_sources(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / 'README').unlink()
                    original = {p.name: p.read_bytes() for p in case.source.iterdir() if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env,
                                          omit=('MAKE', 'BUILD_SHELL', 'CC', 'CXX', 'AR', 'RANLIB', 'SED',
                                                'BUILD_TRIPLE', 'HOST_TRIPLE'))
                        self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {'share/' + DATA_INPUT_SUBDIR[name] + '/' + f: original[f]
                               for f in DATA_INPUT_FILES[name]}
                    payload.update({'share/licenses/' + name + '/' + f: original[f]
                                    for f in DATA_INPUT_NOTICES[name]})
                    if profile == 'default':
                        payload['share/doc/' + name + '/README'] = b'synthetic README\n'
                    self.assert_payload(case, payload)
                    self.assertFalse((case.stage / 'etc').exists())
                    self.assertEqual(original, {p.name: p.read_bytes() for p in case.source.iterdir() if p.is_file()})
                    self.assertEqual(case.events(), [])
                    self.assertFalse((case.source.parent / 'build').exists())
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assert_payload(case, payload)
                    self.assertEqual(case.events(), [])

    def check_data_input_rejections(self, packages):
        for name in packages:
            with self.subTest(name=name), fixture(name) as case:
                data_input_sources(case)
                for phase in ('configure', 'build', 'stage-install'):
                    self.assertEqual(case.run(phase, changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                for relative in DATA_INPUT_FILES[name] + DATA_INPUT_NOTICES[name] + ['README']:
                    path = case.source / relative
                    data = path.read_bytes()
                    for invalid in ('missing', 'empty', 'symlink', 'directory'):
                        path.unlink()
                        if invalid == 'empty':
                            path.write_bytes(b'')
                        elif invalid == 'symlink':
                            path.symlink_to(case.source / 'absent')
                        elif invalid == 'directory':
                            path.mkdir()
                        for phase in ('configure', 'build', 'stage-install'):
                            self.assertNotEqual(case.run(phase).returncode, 0, (name, relative, invalid, phase))
                        self.assertFalse(case.stage.exists())
                        if invalid == 'directory':
                            path.rmdir()
                        elif invalid != 'missing':
                            path.unlink()
                        path.write_bytes(data)
                if name in TIMEZONE_DATA:
                    version = case.source / 'version'
                    for invalid in (b'2026e\n', b'2026f', b'2026f\n\n', b'2026f\nignored', b'2026f\x00\n'):
                        version.write_bytes(invalid)
                        for phase in ('configure', 'build', 'stage-install'):
                            self.assertNotEqual(case.run(phase).returncode, 0, (name, invalid, phase))
                        self.assertFalse(case.stage.exists())
                    version.write_bytes(b'2026f\n')
                    notice = case.source / 'LICENSE'
                    notice.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    notice.write_bytes(b'restored notice')
                self.assertEqual(case.events(), [])
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.parent.mkdir()
                case.stage.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.unlink()
                case.stage.mkdir()
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(case.events(), [])

    def check_data_input_failures(self, packages):
        for name in packages:
            for operation in ('cp', 'chmod'):
                with self.subTest(name=name, operation=operation), fixture(name) as case:
                    data_input_sources(case)
                    tools = case.root / 'tools'
                    tools.mkdir()
                    tool = tools / operation
                    tool.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n' if operation == 'cp' else
                                    '#!/bin/sh\nexit 37\n')
                    tool.chmod(0o700)
                    result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
                    self.assertEqual(result.returncode, 37, result.stderr)
                    partials = [p for p in case.stage.rglob('*') if p.is_file()]
                    self.assertEqual(len(partials), 1)
                    if operation == 'cp':
                        self.assertEqual(partials[0].read_bytes(), b'partial')
                    else:
                        self.assertIn(partials[0].read_bytes(),
                                      [p.read_bytes() for p in case.source.iterdir() if p.is_file()])
                    self.assertEqual(case.events(), [])

    def test_shell_script_previews(self):
        self.check_tool_previews({name: {} for name in SHELL_SCRIPTS},
                                 {'parallel': ['parallel'], 'zsh-completions': ZSH_COMPLETIONS})

    def test_shell_script_phases(self):
        for name in SHELL_SCRIPTS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    shell_script_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / ('src/parallel.1' if name == 'parallel' else 'README.md')).unlink()
                    original = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env,
                                          omit=('MAKE', 'BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'SED',
                                                'BUILD_TRIPLE', 'HOST_TRIPLE'))
                        self.assertEqual(result.returncode, 0, result.stderr)
                    if name == 'parallel':
                        payload = {'bin/parallel': b'synthetic src/parallel\n'}
                        payload.update({'share/licenses/parallel/' + Path(file).name: ('synthetic ' + file + '\n').encode() for file in SCRIPT_NOTICES})
                        if profile == 'default':
                            payload['share/man/man1/parallel.1'] = b'synthetic src/parallel.1\n'
                    else:
                        payload = {'share/zsh-completions/src/' + f: ('synthetic src/' + f + '\n').encode() for f in ZSH_COMPLETIONS}
                        payload['share/licenses/zsh-completions/LICENSE'] = b'synthetic LICENSE\n'
                        if profile == 'default':
                            payload['share/doc/zsh-completions/README.md'] = b'synthetic README.md\n'
                    self.assert_payload(case, payload)
                    self.assertFalse((case.stage / 'etc').exists())
                    self.assertFalse((case.stage / 'usr/share/zsh/site-functions').exists())
                    self.assertEqual(original, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    self.assertEqual(case.events(), [])
                    self.assertFalse((case.source.parent / 'build').exists())
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assert_payload(case, payload)
                    self.assertEqual(case.events(), [])

    def test_shell_script_rejections(self):
        for name in SHELL_SCRIPTS:
            with self.subTest(name=name), fixture(name) as case:
                shell_script_inputs(case)
                for phase in ('configure', 'build', 'stage-install'):
                    self.assertEqual(case.run(phase, changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                mandatory = ['src/parallel', *SCRIPT_NOTICES] if name == 'parallel' else ['LICENSE'] + ['src/' + item for item in ZSH_COMPLETIONS]
                for relative in mandatory:
                    path = case.source / relative
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(b'')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.write_bytes(data)
                doc = case.source / ('src/parallel.1' if name == 'parallel' else 'README.md')
                doc.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no', 'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(case.events(), [])

    def test_shell_script_failures(self):
        for name in SHELL_SCRIPTS:
            with self.subTest(name=name), fixture(name) as case:
                shell_script_inputs(case)
                tools = case.root / 'tools'
                tools.mkdir()
                copy = tools / 'cp'
                copy.write_text('#!/bin/sh\nprintf partial > "$2"\nexit 37\n')
                copy.chmod(0o700)
                result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
                self.assertEqual(result.returncode, 37, result.stderr)
                self.assertTrue(case.stage.exists())
                partials = [p for p in case.stage.rglob('*') if p.is_file()]
                self.assertEqual(len(partials), 1)
                self.assertEqual(partials[0].read_bytes(), b'partial')
                self.assertEqual(case.events(), [])

    def calculator_commands(self, case):
        build = case.source.parent / 'build'
        make = ['-j1', 'SHELL=' + case.env['BUILD_SHELL']]
        return [[str(case.source / 'configure'), '--prefix=/usr', '--build=build-fixture', '--host=target-fixture', '--without-pkg', '--without-libedit', '--without-readline', '--disable-dc-bang-shell'],
                make + ['-C', str(build / 'lib'), 'libbc.a'],
                make + ['-C', str(build / 'bc'), '-o', 'bc.c', '-o', 'bc.h', '-o', 'scan.c', '-o', 'libmath.h', 'bc'],
                make + ['-C', str(build / 'dc'), 'dc']]

    def test_calculator_previews(self):
        self.check_tool_previews({'bc': {}}, {'bc': ['bc', 'dc']})

    def test_calculator_phases(self):
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('bc') as case:
                calculator_inputs(case)
                env = self.plan('base/bc', '--profile', profile)['selection']['environment']
                if profile == 'lean':
                    (case.source / 'doc/dc.1').unlink()
                original = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                payload = {'bin/bc': b'bc', 'bin/dc': b'dc', 'share/licenses/bc/COPYING': b'COPYING', 'share/licenses/bc/COPYING.LIB': b'COPYING.LIB'}
                if profile == 'default':
                    payload.update({'share/man/man1/' + n + '.1': ('doc/' + n + '.1').encode() for n in ('bc', 'dc')})
                self.assert_payload(case, payload)
                self.assertEqual(original, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                self.assertEqual([e['argv'] for e in case.events()], self.calculator_commands(case))
                for event in case.events():
                    self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                    self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                    for key in ('MAKEFLAGS', 'MFLAGS', 'LIBS'):
                        self.assertEqual(event['environment'][key], '')
                configured = case.events()[0]
                self.assertEqual(configured['cwd'], str(case.source.parent / 'build'))
                self.assertEqual(configured['environment']['LEX'], case.env['LEX'])
                self.assertEqual(configured['environment']['YACC'], case.env['YACC'])
                self.assertEqual(len(case.events()), 4)
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertEqual(len(case.events()), 4)

    def test_calculator_rejections(self):
        with fixture('bc') as case:
            calculator_inputs(case)
            for key in ('BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'LEX', 'YACC', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'LEX': 'relative'}, {'YACC': '/missing'}):
                self.assertEqual(case.run('configure', changes=change).returncode, 64)
            for relative in ('configure', 'doc/bc.1', *CALC_INPUTS):
                path = case.source / relative
                data = path.read_bytes()
                path.unlink()
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.unlink()
                path.write_bytes(data)
            self.assertFalse(case.events())
            self.assertEqual(case.run('configure').returncode, 0)
            self.assertNotEqual(case.run('configure').returncode, 0)
            build = case.source.parent / 'build'
            for name in CALC_GENERATED:
                path = build / 'bc' / name
                data = path.read_bytes()
                path.write_bytes(b'wrong generator output')
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_bytes(data)
            config = build / 'config.h'
            original = config.read_bytes()
            for macro, value in itertools.product(CALC_MACROS, ('0', '1')):
                config.write_bytes(original + ('\n#define ' + macro + ' ' + value + '\n').encode())
                self.assertNotEqual(case.run('build').returncode, 0)
            config.write_bytes(original)
            for relative, key in [('lib/Makefile', b'LIBS'), ('bc/Makefile', b'LEXLIB'),
                                  ('dc/Makefile', b'READLINELIB'), ('Makefile', b'YACC'),
                                  ('bc/Makefile', b'LEX')]:
                path = build / relative
                data = path.read_bytes()
                field = key + b' = '
                self.assertIn(field, data)
                path.write_bytes(data.replace(field, field + b'ambient '))
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_bytes(data)
            for relative in ('lib/libbc.a', 'bc/bc', 'dc/dc', 'bc/fbc-bootstrap', 'lib/testmul', 'bc/stale.o'):
                path = build / relative
                path.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                path.unlink()
            self.assertEqual(case.run('build').returncode, 0)
            for relative in ('COPYING', 'COPYING.LIB'):
                path = case.source / relative
                data = path.read_bytes()
                path.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                path.write_bytes(data)
            for relative in ('lib/libbc.a', 'bc/bc', 'dc/dc'):
                path = build / relative
                data, mode = path.read_bytes(), path.stat().st_mode & 0o777
                path.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                path.write_bytes(data)
                path.chmod(mode)
            (case.source / 'doc/dc.1').unlink()
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertFalse(case.stage.exists())
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no', 'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
            case.stage.parent.symlink_to(case.source)
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse((case.source / 'usr').exists())
            case.stage.parent.unlink()
            case.stage.mkdir(parents=True)
            (case.stage / 'partial').write_bytes(b'preserve')
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_calculator_failures(self):
        for failure in ('configure', 'lib', 'bc', 'dc'):
            with self.subTest(failure=failure), fixture('bc') as case:
                calculator_inputs(case)
                if failure != 'configure':
                    self.assertEqual(case.run('configure').returncode, 0)
                partial = case.source / 'partial'
                change = {'FIXTURE_PARTIAL': str(partial)}
                if failure == 'configure':
                    change['FIXTURE_EXIT'] = '37'
                else:
                    change['FIXTURE_FAIL_DIRECTORY'] = str(case.source.parent / 'build' / failure)
                result = case.run('configure' if failure == 'configure' else 'build', changes=change)
                self.assertEqual(result.returncode, 37, result.stderr)
                self.assertEqual(partial.read_bytes(), b'partial')
                self.assertFalse(case.stage.exists())
                self.assertEqual(len(case.events()), {'configure': 1, 'lib': 2, 'bc': 3, 'dc': 4}[failure])

    def test_nettle_profiles(self):
        self.check_tool_previews({'nettle': {}}, {'nettle': ['libnettle.a', 'libhogweed.a']})
        for flag in ('+shared', '-public-key', '+mini-gmp', '+assembler'):
            self.command('base/nettle', '--use=' + flag, code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('nettle') as case:
                nettle_inputs(case)
                env = self.plan('base/nettle', '--profile', profile)['selection']['environment']
                payload = {'lib/' + name: name.encode() for name in ('libnettle.a', 'libhogweed.a')}
                payload.update({'include/nettle/' + name: name.encode() for name in NETTLE_HEADERS})
                payload['include/nettle/version.h'] = (b'#define NETTLE_VERSION_MAJOR 4\n'
                                                     b'#define NETTLE_VERSION_MINOR 0\n'
                                                     b'#define NETTLE_USE_MINI_GMP 0\n')
                payload.update({'lib/pkgconfig/' + name + '.pc': data for name, data in NETTLE_METADATA.items()})
                for name in ('COPYINGv2', 'COPYINGv3', 'COPYING.LESSERv3'):
                    payload['share/licenses/nettle/' + name] = name.encode()
                if profile == 'lean':
                    (case.source / 'README').unlink()
                else:
                    payload['share/doc/nettle/README'] = b'README'
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr', '--libdir=/usr/lib',
                                 '--build=build-fixture', '--host=fixture-unknown-aether', '--disable-shared',
                                 '--enable-static', '--enable-public-key', '--disable-mini-gmp',
                                 '--disable-assembler', '--disable-fat', '--disable-openssl', '--disable-documentation'])
                self.assertEqual(make['argv'], ['-j1', 'SHELL=' + case.env['BUILD_SHELL'], 'libnettle.a', 'libhogweed.a'])
                for event in (cfg, make):
                    self.assertEqual(event['cwd'], str(case.source.parent / 'build'))
                    values = event['environment']
                    self.assertEqual(values['CPPFLAGS'], '-I' + case.env['GMP_PREFIX'] + '/include')
                    self.assertEqual(values['LDFLAGS'], '-L' + case.env['GMP_PREFIX'] + '/lib')
                    self.assertEqual(values['CFLAGS'], '-O2')
                    self.assertEqual(values['CC_FOR_BUILD'], case.env['CC_FOR_BUILD'])
                    self.assertNotEqual(values['CC_FOR_BUILD'], values['CC'])
                    self.assertEqual(values['CONFIG_SITE'], '/dev/null')
                    self.assertEqual(values['MAKEFLAGS'], '')
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_nettle_rejections(self):
        with fixture('nettle') as case:
            inputs = nettle_inputs(case)
            for key in ('CC', 'CC_FOR_BUILD', 'AR', 'RANLIB', 'BUILD_SHELL', 'GMP_PREFIX'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            for changes in ({'HOST_TRIPLE': 'build-fixture'}, {'CC_FOR_BUILD': case.env['CC']},
                            {'CPPFLAGS': '-I/usr/include'}, {'LDFLAGS': '-L/usr/lib'}, {'GMP_PREFIX': '/usr'}):
                self.assertNotEqual(case.run('configure', changes=changes).returncode, 0)
            for path in inputs[-2:]:
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.unlink()
                saved.rename(path)
            gmp_header = inputs[-2]
            original = gmp_header.read_text()
            for marker, value in (('GMP_LIMB_BITS', '32'), ('GMP_NAIL_BITS', '1'),
                                  ('__GNU_MP_VERSION', '5'), ('__GNU_MP_VERSION_MINOR', '2')):
                line, = [line for line in original.splitlines(keepends=True) if line.startswith('#define ' + marker + ' ')]
                for replacement in ('', '#define ' + marker + ' ' + value + '\n', line + line):
                    gmp_header.write_text(original.replace(line, replacement))
                    self.assertNotEqual(case.run('configure').returncode, 0)
                gmp_header.write_text(original)
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            build = case.source.parent / 'build'
            for file, markers in [('config.h', ('HAVE_LIBGMP', 'WITH_HOGWEED')),
                                  ('version.h', ('NETTLE_VERSION_MAJOR', 'NETTLE_VERSION_MINOR', 'NETTLE_USE_MINI_GMP')),
                                  ('config.make', ('CC', 'CC_FOR_BUILD', 'AR', 'RANLIB', 'CPPFLAGS', 'LDFLAGS',
                                                   'PACKAGE_VERSION', 'NUMB_BITS', 'LIBS'))]:
                path = build / file
                original = path.read_text()
                for marker in markers:
                    prefix = ('#define ' if file.endswith('.h') else '') + marker
                    line, = [line for line in original.splitlines(keepends=True)
                             if line.startswith(prefix + (' ' if file.endswith('.h') else ' = '))]
                    failure = ' 9' if file.endswith('.h') else ' = wrong'
                    for replacement in ('', prefix + failure + '\n', line + line):
                        path.write_text(original.replace(line, replacement))
                        self.assertNotEqual(case.run('build').returncode, 0)
                    path.write_text(original)
            for name in ('nettle.pc', 'hogweed.pc'):
                path = build / name
                original = path.read_bytes()
                path.write_bytes(original.replace(b'4.0', b'3.10'))
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_bytes(original)
            for name in ('eccdata', 'ecc-secp256r1.h', 'aes.o', 'libnettle.a', 'version.h'):
                stale = case.source / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            for name in ('eccdata', 'desdata', 'eccdata.stamp', 'aes.o', 'libnettle.a', 'libhogweed.a'):
                stale = build / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'libhogweed.a'}).returncode, 0)
            self.assertFalse(case.stage.exists())
            (build / 'libnettle.a').unlink()
            self.assertEqual(case.run('build').returncode, 0)
            payload_inputs = [build / name for name in ('libnettle.a', 'libhogweed.a', 'nettle.pc', 'hogweed.pc', 'version.h')]
            payload_inputs += [case.source / name for name in (*NETTLE_HEADERS, 'COPYINGv2', 'COPYINGv3', 'COPYING.LESSERv3')]
            for path in payload_inputs:
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                saved.rename(path)
                self.assertFalse(case.stage.exists())
            metadata = build / 'hogweed.pc'
            original = metadata.read_bytes()
            metadata.write_bytes(original.replace(b'-lgmp', b'-lhost'))
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            metadata.write_bytes(original)
            (case.source / 'README').unlink()
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertFalse(case.stage.exists())
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no', 'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
            case.stage.parent.symlink_to(case.source)
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            case.stage.parent.unlink()
            case.stage.mkdir(parents=True)
            (case.stage / 'partial').write_bytes(b'preserve')
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_relp_profiles(self):
        self.check_tool_previews({'librelp': {}}, {'librelp': ['librelp.a']})
        for flag in ('+shared', '-tls', '-tls-openssl', '-threads'):
            self.command('base/librelp', '--use=' + flag, code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('librelp') as case:
                relp_inputs(case)
                env = self.plan('base/librelp', '--profile', profile)['selection']['environment']
                payload = {'lib/librelp.a': b'src/.libs/librelp.a', 'include/librelp.h': b'src/librelp.h'}
                for name in ('COPYING', 'COPYING.ASL20', 'LICENSES/Apache-2.0.txt'):
                    payload['share/licenses/librelp/' + name] = name.encode()
                if profile == 'lean':
                    (case.source / 'README').unlink()
                else:
                    payload['share/doc/librelp/README'] = b'README'
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr', '--libdir=/usr/lib',
                                 '--build=build-fixture', '--host=fixture-unknown-aether',
                                 '--disable-shared', '--enable-static', '--enable-tls', '--enable-tls-openssl',
                                 '--disable-debug', '--disable-valgrind'])
                self.assertEqual(make['argv'], ['-j1', '-C', 'src', 'SHELL=' + case.env['BUILD_SHELL'],
                                 'PTHREADS_CFLAGS=-pthread', 'librelp_la_LIBADD=', 'LIBS=', 'librelp.la'])
                gnu, ssl = case.root / 'gnutls', case.root / 'openssl'
                for event in (cfg, make):
                    self.assertEqual(event['cwd'], str(case.source.parent / 'build'))
                    values = event['environment']
                    self.assertEqual(values['GNUTLS_CFLAGS'], f'-I{gnu}/include')
                    self.assertEqual(values['GNUTLS_LIBS'], f'{gnu}/lib/libgnutls.a')
                    self.assertEqual(values['OPENSSL_CFLAGS'], f'-I{ssl}/include')
                    self.assertEqual(values['OPENSSL_LIBS'], f'{ssl}/lib/libssl.a {ssl}/lib/libcrypto.a')
                    self.assertEqual(values['PKG_CONFIG'], 'false')
                    self.assertEqual(values['PKG_CONFIG_PATH'], '')
                    self.assertEqual(values['PKG_CONFIG_LIBDIR'], '/dev/null')
                    self.assertEqual(values['CFLAGS'], '-O2 -pthread')
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_relp_rejections(self):
        with fixture('librelp') as case:
            inputs = relp_inputs(case)
            for key in ('CC', 'AR', 'RANLIB', 'BUILD_SHELL', 'GNUTLS_PREFIX', 'OPENSSL_PREFIX'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            for changes in ({'HOST_TRIPLE': 'build-fixture'}, {'CPPFLAGS': '-I/usr/include'},
                            {'LDFLAGS': '-L/usr/lib'}, {'GNUTLS_PREFIX': '/usr'}):
                self.assertNotEqual(case.run('configure', changes=changes).returncode, 0)
            for path in inputs:
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.unlink()
                saved.rename(path)
            for path in inputs:
                if path.name in ('gnutls.h', 'opensslv.h'):
                    original = path.read_text()
                    path.write_text(original.replace('"3.', '"2.'))
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.write_text(original)
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            build = case.source.parent / 'build'
            for file, marker in [('config.h', 'ENABLE_TLS'), ('config.h', 'ENABLE_TLS_OPENSSL'),
                                 ('config.h', 'WITH_TLS'), ('config.h', 'HAVE_GNUTLS_CERTIFICATE_SET_VERIFY_FUNCTION'),
                                 ('config.log', 'ac_cv_search_pthread_create'), ('config.log', 'ac_cv_search_socket'),
                                 ('config.log', 'ac_cv_search_clock_gettime'), ('src/Makefile', 'GNUTLS_LIBS'),
                                 ('src/Makefile', 'OPENSSL_CFLAGS')]:
                path = build / file
                original = path.read_text()
                lines = original.splitlines(keepends=True)
                prefix = ('#define ' if file == 'config.h' else '') + marker
                line, = [s for s in lines if s.split('=')[0].strip() == marker or s == prefix + ' 1\n']
                failure = {'config.h': ' 0', 'config.log': '=no', 'src/Makefile': ' = -lhost'}[file]
                for replacement in ('', prefix + failure + '\n', line + line):
                    path.write_text(original.replace(line, replacement))
                    self.assertNotEqual(case.run('build').returncode, 0)
                path.write_text(original)
            for name in ('librelp.la', 'librelp_la-tcp.lo', 'librelp_la-gnutls_fingerprint.o'):
                stale = build / 'src' / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'src/.libs/librelp.a'}).returncode, 0)
            self.assertEqual(case.run('build').returncode, 0)
            for path in (build / 'src/.libs/librelp.a', case.source / 'src/librelp.h', inputs[-1],
                         case.source / 'COPYING', case.source / 'COPYING.ASL20', case.source / 'LICENSES/Apache-2.0.txt'):
                saved = path.rename(path.with_suffix('.saved'))
                path.symlink_to(saved)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                saved.rename(path)
                self.assertFalse(case.stage.exists())

    def test_gpg_error_profiles(self):
        self.check_tool_previews({'libgpg-error': {}}, {'libgpg-error': ['libgpg-error.a']})
        for flag in ('+shared', '-threads', '+tools'):
            self.command('base/libgpg-error', '--use=' + flag, code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('libgpg-error') as case:
                gpg_error_inputs(case)
                env = self.plan('base/libgpg-error', '--profile', profile)['selection']['environment']
                header = case.env['FIXTURE_GPG_HEADER'].encode()
                payload = {'lib/libgpg-error.a': b'src/.libs/libgpg-error.a',
                           'include/gpg-error.h': header, 'include/gpgrt.h': header,
                           'share/licenses/libgpg-error/COPYING': b'COPYING',
                           'share/licenses/libgpg-error/COPYING.LIB': b'COPYING.LIB'}
                if profile == 'lean':
                    (case.source / 'README').unlink()
                else:
                    payload['share/doc/libgpg-error/README'] = b'README'
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, headers, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr',
                                 '--libdir=/usr/lib', '--build=build-fixture', '--host=fixture-unknown-aether',
                                 '--disable-shared', '--enable-static', '--enable-threads=posix',
                                 '--disable-nls', '--disable-languages', '--disable-doc', '--disable-tests'])
                base = ['-j1', '-C', 'src', 'SHELL=' + case.env['BUILD_SHELL']]
                self.assertEqual(headers['argv'], base + case.env['FIXTURE_BUILD_FILES'].split())
                self.assertEqual(make['argv'], base + ['libgpg-error.la'])
                for event in case.events():
                    self.assertEqual(event['cwd'], str(case.source.parent / 'build'))
                    for key in ('CC', 'CC_FOR_BUILD', 'AWK', 'AR', 'RANLIB'):
                        self.assertEqual(event['environment'][key], case.env[key])
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_gpg_error_rejections(self):
        with fixture('libgpg-error') as case:
            layout = gpg_error_inputs(case)
            for key in ('CC_FOR_BUILD', 'CPP', 'AWK', 'HOST_TRIPLE'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            for changes in ({'CC_FOR_BUILD': case.env['CC']}, {'BUILD_TRIPLE': case.env['HOST_TRIPLE']},
                            {'HOST_TRIPLE': 'fixture-unknown-linux-gnu'}):
                self.assertNotEqual(case.run('configure', changes=changes).returncode, 0)
            fallback = layout.rename(layout.with_name('lock-obj-pub.aether.h'))
            self.assertNotEqual(case.run('configure').returncode, 0)
            layout.symlink_to(fallback)
            self.assertNotEqual(case.run('configure').returncode, 0)
            layout.unlink()
            fallback.rename(layout)
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            src = case.source.parent / 'build/src'
            for path, line in [(src / 'Makefile', 'mkheader_opts ='), (src / 'Makefile', 'CPP = cpp'),
                               (src.parent / 'config.h', '#define USE_POSIX_THREADS 0')]:
                saved = path.read_bytes()
                path.write_bytes(saved + (line + '\n').encode())
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_bytes(saved)
            original = layout.read_text()
            layout.write_text(original.replace('_priv[24]', '_priv[16]'))
            self.assertNotEqual(case.run('build').returncode, 0)
            layout.write_text(original)
            for name in ('mkheader', 'mkerrcodes', 'lock-obj-pub.native.h', 'gpgrt.h', 'libgpg-error.la'):
                stale = src / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertEqual(case.run('build').returncode, 0)
            for path in (src / 'gpgrt.h', src / '.libs/libgpg-error.a', case.source / 'COPYING.LIB', layout):
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                saved.rename(path)
            layout.write_text(original.replace('{{0}}', '{{1}}'))
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            layout.write_text(original)
            (src / 'gpgrt.h').write_text('different')
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertFalse(case.stage.exists())
        for changes, events in [({'FIXTURE_OMIT_OUTPUT': 'src/code-from-errno.h'}, 2),
                                ({'FIXTURE_GPG_HEADER': 'wrong layout'}, 2),
                                ({'FIXTURE_FAIL_TARGET': 'libgpg-error.la'}, 3),
                                ({'FIXTURE_OMIT_OUTPUT': 'src/.libs/libgpg-error.a'}, 3)]:
            with self.subTest(changes=changes), fixture('libgpg-error') as case:
                gpg_error_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                result = case.run('build', changes=changes)
                self.assertNotEqual(result.returncode, 0)
                if 'FIXTURE_FAIL_TARGET' in changes:
                    self.assertEqual(result.returncode, 37)
                self.assertEqual(len(case.events()), events)
                self.assertFalse(case.stage.exists())

    def test_bash_profiles(self):
        self.check_tool_previews({'bash': {}}, {})
        for flag in ('+sh', '+readline', '+patches'):
            self.command('base/bash', '--use=' + flag, code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('bash') as case:
                bash_inputs(case)
                env = self.plan('base/bash', '--profile', profile)['selection']['environment']
                payload = {'bin/bash': b'bash', 'share/licenses/bash/COPYING': b'COPYING'}
                if profile == 'lean':
                    (case.source / 'doc/bash.1').unlink()
                else:
                    payload['share/man/man1/bash.1'] = b'doc/bash.1'
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr',
                                 '--build=build-fixture', '--host=build-fixture', '--disable-nls',
                                 '--disable-readline', '--disable-history', '--disable-bang-history',
                                 '--disable-progcomp', '--without-bash-malloc'])
                self.assertEqual(make['argv'], ['-j1', 'SHELL=' + case.env['BUILD_SHELL'], 'bash'])
                for event in (cfg, make):
                    self.assertEqual(event['cwd'], str(case.source.parent / 'build'))
                    for key in ('CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS'):
                        self.assertEqual(event['environment'][key], case.env[key + '_FOR_BUILD'])
                    self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_bash_rejections(self):
        with fixture('bash') as case:
            bash_inputs(case)
            for key in ('CC_FOR_BUILD', 'AR_FOR_BUILD', 'RANLIB_FOR_BUILD', 'BUILD_SHELL', 'BUILD_TRIPLE'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            level = case.source / 'patchlevel.h'
            for value in ('20', '0\n#define PATCHLEVEL 1', ''):
                level.write_text('#define PATCHLEVEL ' + value + '\n')
                self.assertNotEqual(case.run('configure').returncode, 0)
            self.assertEqual(case.events(), [])
            level.write_text('#define PATCHLEVEL 0\n')
            self.assertEqual(case.run('configure').returncode, 0)
            build = case.source.parent / 'build'
            for file, line in [('Makefile', 'READLINE_LIB = -lreadline'), ('builtins/Makefile', 'CC_FOR_BUILD = cc')]:
                path = build / file
                saved = path.read_bytes()
                path.write_bytes(saved + (line + '\n').encode())
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_bytes(saved)
            for name in ('bash', 'shell.o', 'bashversion', 'builtins/mkbuiltins'):
                stale = build / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'bash'}).returncode, 0)
            self.assertEqual(case.run('build').returncode, 0)
            other = case.root / 'other'
            self.assertEqual(case.run('stage-install', changes={'STAGEDIR': str(other)}).returncode, 64)
            self.assertFalse(other.exists())
            self.assertFalse(case.stage.exists())
            for path in (build / 'bash', case.source / 'COPYING', case.source / 'doc/bash.1', level):
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                saved.rename(path)
                self.assertFalse(case.stage.exists())

    def test_coreutils_profiles(self):
        self.check_tool_previews({'coreutils': {}}, {'coreutils': ['tail', 'sort']})
        self.command('base/coreutils', '--use=+cut', code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('coreutils') as case:
                coreutils_inputs(case)
                env = self.plan('base/coreutils', '--profile', profile)['selection']['environment']
                payload = {'share/licenses/coreutils/COPYING': b'COPYING'}
                for name in ('tail', 'sort'):
                    payload['bin/' + name] = ('src/' + name).encode()
                    if profile == 'lean':
                        (case.source / 'man' / (name + '.1')).unlink()
                    else:
                        payload['share/man/man1/' + name + '.1'] = ('man/' + name + '.1').encode()
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, headers, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr',
                                 '--build=build-fixture', '--host=target-fixture', '--disable-nls',
                                 '--disable-acl', '--disable-xattr', '--disable-libcap', '--disable-libsmack',
                                 '--without-selinux', '--without-libgmp', '--without-openssl'])
                self.assertEqual(cfg['environment']['CONFIG_SITE'], '/dev/null')
                base = ['-j1', 'SHELL=' + case.env['BUILD_SHELL']]
                self.assertEqual(headers['argv'], base + ['-f', 'Makefile', '-f', '-', 'origins-coreutils-headers'])
                self.assertEqual(headers['stdin'], 'origins-coreutils-headers: $(filter lib/% src/version.c src/version.h src/coreutils.h,$(BUILT_SOURCES))\n')
                self.assertEqual(make['argv'], base + ['src/tail', 'src/sort'])
                for event in case.events():
                    self.assertEqual(event['cwd'], str(case.source.parent / 'build'))
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_coreutils_rejections(self):
        with fixture('coreutils') as case:
            coreutils_inputs(case)
            for key in ('CC', 'AR', 'RANLIB', 'BUILD_SHELL', 'HOST_TRIPLE'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            self.assertNotEqual(case.run('configure', changes={'HOST_TRIPLE': 'build-fixture'}).returncode, 0)
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            build = case.source.parent / 'build'
            config = build / 'Makefile'
            original = config.read_bytes()
            config.write_bytes(original + b'LIB_CRYPTO = -lcrypto\n')
            self.assertNotEqual(case.run('build').returncode, 0)
            config.write_bytes(original)
            for name in ('tail', 'sort', 'tail.o', 'sort.o'):
                stale = build / 'src' / name
                stale.touch()
                self.assertNotEqual(case.run('build').returncode, 0)
                stale.unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertEqual(case.run('build', changes={'FIXTURE_FAIL_TARGET': 'src/sort'}).returncode, 37)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'src/tail'}).returncode, 0)
            (build / 'src/sort').unlink()
            self.assertEqual(case.run('build').returncode, 0)
            for path in (build / 'src/sort', build / 'src/tail', case.source / 'COPYING',
                         case.source / 'man/tail.1', case.source / 'man/sort.1'):
                saved = path.rename(path.with_suffix('.saved'))
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.symlink_to(saved)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                path.unlink()
                saved.rename(path)
                self.assertFalse(case.stage.exists())

    def test_logrotate_profiles(self):
        self.check_tool_previews({'logrotate': {}}, {})
        for flag in ('+acl', '+selinux', '+service'):
            self.command('base/logrotate', '--use=' + flag, code=64)
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('logrotate') as case:
                logrotate_inputs(case)
                env = self.plan('base/logrotate', '--profile', profile)['selection']['environment']
                build = case.source.parent / 'build'
                if profile == 'lean':
                    (case.source / 'logrotate.conf.5').unlink()
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    result = case.run(phase, changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                cfg, make = case.events()
                self.assertEqual(cfg['argv'], [str(case.source / 'configure'), '--prefix=/usr',
                                 '--build=build-fixture', '--host=target-fixture',
                                 '--without-acl', '--without-selinux'])
                popt, iconv = case.root / 'popt', case.root / 'iconv'
                self.assertEqual(cfg['environment']['LIBS'], str(iconv / 'lib/libiconv.a'))
                self.assertEqual(cfg['environment']['CPPFLAGS'], f'-I{popt}/include -I{iconv}/include')
                self.assertEqual(cfg['environment']['LDFLAGS'], f'-L{popt}/lib')
                self.assertEqual(cfg['environment']['CONFIG_SITE'], '/dev/null')
                self.assertEqual(make['argv'], ['-j1', 'SHELL=' + case.env['BUILD_SHELL'],
                                 f'LIBS={popt}/lib/libpopt.a {iconv}/lib/libiconv.a', 'logrotate'])
                self.assertEqual([cfg['cwd'], make['cwd']], [str(build)] * 2)
                payload = {'sbin/logrotate': b'logrotate', 'share/licenses/logrotate/COPYING': b'COPYING'}
                for dep, notices in [('popt', ['COPYING']), ('libiconv', ['COPYING', 'COPYING.LIB', 'libcharset-COPYING.LIB'])]:
                    for notice in notices:
                        path = 'share/licenses/' + dep + '/' + notice
                        payload['share/licenses/logrotate/' + dep + '/' + notice] = path.encode()
                if profile == 'default':
                    payload.update({'share/man/man8/logrotate.8': b'logrotate.8',
                                    'share/man/man5/logrotate.conf.5': b'logrotate.conf.5'})
                self.assert_payload(case, payload)
                self.assertEqual(list(case.stage.iterdir()), [case.stage / 'usr'])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_logrotate_rejections(self):
        with fixture('logrotate') as case:
            providers = logrotate_inputs(case)
            build = case.source.parent / 'build'
            for key in ('CC', 'BUILD_SHELL', 'POPT_PREFIX', 'ICONV_PREFIX', 'HOST_TRIPLE', 'CFLAGS'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            for path in providers + [case.source / 'configure']:
                held = path.rename(path.with_name(path.name + '-held'))
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.symlink_to(held)
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.unlink()
                held.rename(path)
            self.assertFalse(build.exists())
            self.assertEqual(case.events(), [])
            self.assertEqual(case.run('configure').returncode, 0)
            self.assertNotEqual(case.run('configure').returncode, 0)
            for file, change in [('Makefile', 'CC = /ambient'), ('Makefile', 'LIBS = -lother'), ('Makefile', 'CPPFLAGS = -I/host'),
                                 ('config.h', '#define HAVE_LIBACL 1'), ('config.h', '#define HAVE_LIBSELINUX 1')]:
                path = build / file
                before = path.read_text()
                path.write_text(before + change + '\n')
                self.assertNotEqual(case.run('build').returncode, 0)
                path.write_text(before)
            for file in ('logrotate', 'config.o', 'log.o', 'logrotate.o'):
                (build / file).symlink_to('missing')
                self.assertNotEqual(case.run('build').returncode, 0)
                (build / file).unlink()
            self.assertEqual(len(case.events()), 1)
            self.assertNotEqual(case.run('build', changes={'FIXTURE_OMIT_OUTPUT': 'logrotate'}).returncode, 0)
            self.assertEqual(case.run('build').returncode, 0)
            for path in [build / 'logrotate', build / 'logrotate.8', case.source / 'logrotate.conf.5',
                         case.source / 'COPYING', *providers]:
                held = path.rename(path.with_name(path.name + '-held'))
                path.symlink_to(held)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                path.unlink()
                held.rename(path)

            tools = case.root / 'tools'
            tools.mkdir()
            copy = tools / 'cp'
            copy.write_text('#!/bin/sh\nexit 37\n')
            copy.chmod(0o700)
            result = case.run('stage-install', changes={'PATH': str(tools) + ':' + case.env['PATH']})
            self.assertEqual(result.returncode, 37)
            self.assertFalse((case.stage / 'usr/sbin/logrotate').exists())

    def terminal_dependency_commands(self, case):
        name = case.package
        build = case.source.parent / 'build'
        configure = [str(case.source / 'configure'), '--prefix=/usr']
        if name == 'tmux':
            configure += ['--sysconfdir=/etc', '--build=build-fixture', '--host=target-fixture', '--enable-static', '--with-TERM=screen', '--disable-debug', '--disable-asan', '--disable-fuzzing', '--disable-utempter', '--disable-utf8proc', '--disable-systemd', '--disable-cgroups', '--disable-sixel', '--disable-jemalloc']
            make = ['-j1', 'SHELL=' + case.env['BUILD_SHELL'], 'tmux']
        else:
            configure += ['--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture', '--disable-shared', '--enable-static', '--disable-examples']
            make = ['-j1', 'SHELL=' + case.env['BUILD_SHELL'], '-C', str(build / 'src'), 'all']
        return [configure, make]

    def test_terminal_dependency_previews(self):
        self.check_tool_previews({name: {} for name in TERMINAL_DEPS},
                                 {'tmux': ['tmux'], 'libedit': ['libedit.a']})

    def test_terminal_dependency_phases(self):
        for name in TERMINAL_DEPS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    terminal_dependency_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        for path in ([case.source / 'tmux.1'] if name == 'tmux' else [case.source / 'doc/editline.3.roff', case.source / 'doc/editline.7.roff']):
                            path.unlink()
                    before = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {'share/licenses/' + name + ('/COPYING' if name == 'tmux' else '/copying.txt'): b'COPYING',
                               'share/licenses/' + name + '/ncurses-copying.txt': b'share/licenses/ncurses/copying.txt'}
                    if name == 'tmux':
                        payload.update({'bin/tmux': b'tmux', 'share/licenses/tmux/libevent-license.txt': b'share/licenses/libevent/license.txt'})
                        if profile == 'default':
                            payload['share/man/man1/tmux.1'] = b'manual /etc\n'
                    else:
                        payload.update({'lib/libedit.a': b'src/.libs/libedit.a', 'include/histedit.h': b'src/histedit.h'})
                        if profile == 'default':
                            payload.update({'share/man/man' + n + '/' + stem + '.' + n: ('doc/' + stem + '.' + n + '.roff').encode() for stem, n in [('editline', '3'), ('editline', '7'), ('editrc', '5')]})
                    self.assert_payload(case, payload)
                    self.assertEqual(before, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    self.assertEqual([e['argv'] for e in case.events()[:2]], self.terminal_dependency_commands(case))
                    for event in case.events()[:2]:
                        self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(event['environment']['MAKEFLAGS'], '')
                        self.assertEqual(event['environment']['MFLAGS'], '')
                    configure = case.events()[0]['environment']
                    self.assertEqual(configure['LIBS'], '')
                    if name == 'tmux':
                        self.assertEqual(configure['LIBEVENT_CORE_CFLAGS'], '-I' + case.env['EVENT_PREFIX'] + '/include')
                        self.assertEqual(configure['LIBEVENT_CORE_LIBS'], case.env['EVENT_PREFIX'] + '/lib/libevent.a')
                        self.assertEqual(configure['LIBTINFO_CFLAGS'], '-I' + str(case.source.parent / 'build/include') + ' -I' + case.env['TINFO_PREFIX'] + '/include')
                        self.assertEqual(configure['LIBTINFO_LIBS'], case.env['TINFO_PREFIX'] + '/lib/libtinfo.a')
                        self.assertEqual(configure['PKG_CONFIG'], case.env['PKG_CONFIG'])
                        self.assertEqual(case.events()[2]['argv'], ['-e', 's|@SYSCONFDIR@|/etc|g', str(case.source / 'tmux.1')]) if profile == 'default' else self.assertEqual(len(case.events()), 2)
                    else:
                        self.assertEqual(configure['CPPFLAGS'], '-I' + case.env['TINFO_PREFIX'] + '/include')
                        self.assertEqual(configure['LDFLAGS'], '-L' + case.env['TINFO_PREFIX'] + '/lib ' + case.env['LDFLAGS'])
                        self.assertEqual(configure['AWK'], case.env['AWK'])
                        self.assertEqual(configure['NROFF'], case.env['NROFF'])
                    count = len(case.events())
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), count)

    def test_terminal_dependency_rejections(self):
        for name in TERMINAL_DEPS:
            with self.subTest(name=name), fixture(name) as case:
                terminal_dependency_inputs(case)
                keys = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE', 'TINFO_PREFIX'] + (['YACC', 'PKG_CONFIG', 'EVENT_PREFIX'] if name == 'tmux' else ['AWK', 'NROFF'])
                for key in keys:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for changes in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'TINFO_PREFIX': '/unsafe path'}):
                    self.assertEqual(case.run('configure', changes=changes).returncode, 64)
                providers = [Path(case.env['TINFO_PREFIX']) / p for p in ('include/term.h', 'include/curses.h', 'lib/libtinfo.a', 'share/licenses/ncurses/copying.txt')]
                if name == 'libedit':
                    providers.append(Path(case.env['TINFO_PREFIX']) / 'include/termcap.h')
                else:
                    providers += [Path(case.env['EVENT_PREFIX']) / p for p in ('include/event2/event.h', 'include/event2/event-config.h', 'lib/libevent.a', 'share/licenses/libevent/license.txt')]
                for path in providers:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.events())
                self.assertEqual(case.run('configure').returncode, 0)
                output = case.source.parent / 'build'
                self.assertNotEqual(case.run('configure').returncode, 0)
                makefile = output / ('Makefile' if name == 'tmux' else 'src/Makefile')
                original = makefile.read_bytes()
                mutations = [(b'LIBS = ', b'LIBS = -lambient ')]
                mutations += [(b'DEFS = ', b'DEFS = -DHAVE_SYSTEMD=1 '), (b'YACC = ', b'YACC = /ambient/'), (b'DEFAULT_TERM = screen', b'DEFAULT_TERM = xterm'), (b'AM_LDFLAGS = -static', b'AM_LDFLAGS = -shared'), (b'-DHAVE_FORKPTY=1', b'-DHAVE_FORKPTY=0'), (b'AM_CPPFLAGS = ', b'AM_CPPFLAGS = -I/ambient ')] if name == 'tmux' else [(b'CPPFLAGS = ', b'CPPFLAGS = -I/ambient '), (b'AWK = ', b'AWK = /ambient/'), (b'NROFF = ', b'NROFF = /ambient/')]
                for old, new in mutations:
                    makefile.write_bytes(original.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                makefile.write_bytes(original)
                extra = output / ('include/ncurses.h' if name == 'tmux' else 'config.h')
                original = extra.read_bytes()
                extra.write_bytes(b'wrong configuration')
                self.assertNotEqual(case.run('build').returncode, 0)
                extra.write_bytes(original)
                for rel in (['tmux', 'cmd-parse.c', 'cmd-parse.o'] if name == 'tmux' else ['src/libedit.la', 'src/vi.h', 'src/.libs']):
                    stale = output / rel
                    stale.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    stale.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = providers + [case.source / 'COPYING', output / ('tmux' if name == 'tmux' else 'src/.libs/libedit.a')]
                required += [case.source / 'src/histedit.h', output / 'src/help.h'] if name == 'libedit' else []
                for path in required:
                    data, mode = path.read_bytes(), path.stat().st_mode & 0o777
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.write_bytes(data)
                    path.chmod(mode)
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong')}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_terminal_dependency_failures(self):
        for name in TERMINAL_DEPS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    terminal_dependency_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    result = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(result.returncode, 37, result.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
        for change in ({'FIXTURE_EXIT': '37'}, {'FIXTURE_SED_EMPTY': 'yes'}, {'FIXTURE_SED_RAW': 'yes'}):
            with self.subTest(transform=change), fixture('tmux') as case:
                terminal_dependency_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertEqual(case.run('build').returncode, 0)
                result = case.run('stage-install', changes=change)
                self.assertEqual(result.returncode, 37 if 'FIXTURE_EXIT' in change else 64)
                self.assertTrue(case.stage.exists())
                self.assertEqual(len(case.events()), 3)

    def file_admin_commands(self, case):
        name = case.package
        configure = [str(case.source / 'configure'), '--prefix=/usr', '--libdir=/usr/lib']
        if name == 'attr':
            configure.append('--sysconfdir=/etc')
        configure += ['--build=build-fixture', '--host=target-fixture', '--disable-shared', '--enable-static', '--disable-nls']
        build = ['-j1', 'SHELL=' + case.env['BUILD_SHELL'], 'LDFLAGS=' + case.env['LDFLAGS'] + ' -all-static', 'lib' + name + '.la', *FILE_COMMANDS[name]]
        return [configure, build]

    def test_file_admin_previews(self):
        self.check_tool_previews({name: {} for name in FILE_ADMIN},
                                 {name: [*FILE_COMMANDS[name], 'lib' + name + '.a'] for name in FILE_ADMIN})

    def test_file_admin_phases(self):
        for name in FILE_ADMIN:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    file_admin_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        for command in FILE_COMMANDS[name]:
                            (case.source / 'man/man1' / (command + '.1')).unlink()
                    before = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        result = case.run(phase, changes=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                    payload = {'lib/lib' + name + '.a': ('.libs/lib' + name + '.a').encode()}
                    payload.update({'bin/' + command: command.encode() for command in FILE_COMMANDS[name]})
                    payload.update({f'share/licenses/{name}/' + Path(p).name: p.encode() for p in FILE_NOTICES})
                    installed = ['attr/' + h for h in FILE_HEADERS[name]] if name == 'attr' else ['sys/acl.h', 'acl/libacl.h']
                    payload.update({'include/' + h: b'extern int synthetic;\n' for h in installed})
                    if name == 'attr':
                        payload['share/examples/attr/xattr.conf'] = b'xattr.conf'
                        self.assertFalse((case.stage / 'etc').exists())
                    if profile == 'default':
                        payload.update({'share/man/man1/' + command + '.1': ('man/man1/' + command + '.1').encode() for command in FILE_COMMANDS[name]})
                    self.assert_payload(case, payload)
                    self.assertEqual(before, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events[:2]], self.file_admin_commands(case))
                    output = case.source.parent / 'build'
                    self.assertEqual([e['cwd'] for e in events[:2]], [str(output)] * 2)
                    for index, event in enumerate(events[:2]):
                        record = event['environment']
                        self.assertEqual(record['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(record['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(record['LIBS'], '')
                        self.assertEqual(record['MAKEFLAGS'], '')
                        self.assertEqual(record['MFLAGS'], '')
                        self.assertEqual(record['SED'], case.env['SED'])
                        self.assertEqual(record['CPPFLAGS'], case.env['CPPFLAGS'] + (' -I' + case.env['ATTR_PREFIX'] + '/include' if name == 'acl' and index == 0 else ''))
                    pattern = 's/^EXPORT /extern /' if name == 'attr' else r's/\<EXPORT\>/extern/'
                    self.assertEqual([e['argv'] for e in events[2:]], [['-e', pattern, str(case.source / 'include' / h)] for h in FILE_HEADERS[name]])
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(events))

    def test_file_admin_rejections(self):
        for name in FILE_ADMIN:
            with self.subTest(name=name), fixture(name) as case:
                file_admin_inputs(case)
                keys = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'SED', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE']
                if name == 'acl':
                    keys.append('ATTR_PREFIX')
                    for prefix in ('/path with spaces', 'relative', '/target;bad'):
                        self.assertEqual(case.run('configure', changes={'ATTR_PREFIX': prefix}).returncode, 64)
                for key in keys:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'SED': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                inputs = [case.source / 'configure', *[case.source / 'include' / p for p in FILE_HEADERS[name]]]
                if name == 'acl':
                    inputs.append(Path(case.env['ATTR_PREFIX']) / 'include/attr/error_context.h')
                for path in inputs:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                config = output / 'include/config.h'
                data = config.read_bytes()
                macros = ['USE_OPENAT2', 'UNSAFE_RESTORE_WARNINGS'] + (['HAVE_ATTR_ERROR_CONTEXT_H'] if name == 'acl' else [])
                for macro in macros:
                    config.write_bytes(data.replace(macro.encode() + b' 1', macro.encode() + b' 0'))
                    self.assertNotEqual(case.run('build').returncode, 0)
                config.write_bytes(data)
                makefile = output / 'Makefile'
                data = makefile.read_bytes()
                mutations = [(b'LIBS = ', b'LIBS = -lambient'), (b'LTLIBINTL = ', b'LTLIBINTL = -lintl'), (b'SED = ', b'SED = /ambient/')]
                mutations += [(b'sysconfdir = /etc', b'sysconfdir = /usr/etc')] if name == 'attr' else [(b'CPPFLAGS = ', b'CPPFLAGS = -I/ambient ')]
                for old, new in mutations:
                    makefile.write_bytes(data.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                makefile.write_bytes(data)
                for stale in ['.libs', 'libmisc.la', 'lib' + name + '.la', *FILE_COMMANDS[name]]:
                    path = output / stale
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    path.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / p for p in FILE_CONFIG + ['.libs/lib' + name + '.a', '.libs/libmisc.a', 'libmisc.la', *FILE_COMMANDS[name]]]
                required += [case.source / p for p in FILE_NOTICES] + [case.source / 'include' / p for p in FILE_HEADERS[name]]
                required += [case.source / 'xattr.conf'] if name == 'attr' else [Path(case.env['ATTR_PREFIX']) / 'include/attr/error_context.h']
                for path in required:
                    data = path.read_bytes()
                    mode = path.stat().st_mode & 0o777
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                    path.chmod(mode)
                (case.source / 'man/man1' / (FILE_COMMANDS[name][0] + '.1')).unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_file_admin_failures(self):
        for name in FILE_ADMIN:
            for phase in ('configure', 'build', 'stage-install'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    file_admin_inputs(case)
                    if phase != 'configure':
                        self.assertEqual(case.run('configure').returncode, 0)
                    if phase == 'stage-install':
                        self.assertEqual(case.run('build').returncode, 0)
                    partial = case.source / 'partial'
                    result = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(result.returncode, 37, result.stderr)
                    if phase != 'stage-install':
                        self.assertEqual(partial.read_bytes(), b'partial')
                        self.assertFalse(case.stage.exists())
                    else:
                        self.assertTrue(case.stage.exists())
                    self.assertEqual(len(case.events()), {'configure': 1, 'build': 2, 'stage-install': 3}[phase])

        for name in FILE_ADMIN:
            for change in ({'FIXTURE_SED_EMPTY': 'yes'}, {'FIXTURE_SED_RAW': 'yes'}):
                with self.subTest(name=name, transform=change), fixture(name) as case:
                    file_admin_inputs(case)
                    self.assertEqual(case.run('configure').returncode, 0)
                    self.assertEqual(case.run('build').returncode, 0)
                    self.assertNotEqual(case.run('stage-install', changes=change).returncode, 0)
                    self.assertTrue(case.stage.exists())
                    self.assertEqual(len(case.events()), 3 if name == 'attr' else 4)

    def log_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture', '--disable-shared', '--enable-static']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'libestr':
            return [[str(case.source / 'configure'), *common, '--disable-testbench'],
                    ['-j1', '-C', 'src', shell, 'libestr.la']]
        prepared = case.source.parent / 'prepared'
        return [['-v', '--install'], [str(prepared / 'configure'), *common],
                ['-j1', shell, 'libfastjson.la']]

    def test_log_library_previews(self):
        self.check_tool_previews({name: {} for name in LOG_LIBS}, {name: [LOG_ARCHIVES[name]] for name in LOG_LIBS})

    def test_log_library_phases(self):
        for name in LOG_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    log_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / ('README' if name == 'libestr' else 'README.md')).unlink()
                    source_before = {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        if name == 'libfastjson' and profile == 'lean' and phase == 'build':
                            (case.source.parent / 'build/Makefile').write_bytes(b'LIBS =  -lm\n')
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'LIBS': '-lambient', 'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    subdir = 'src/' if name == 'libestr' else ''
                    payload = {'lib/' + LOG_ARCHIVES[name]: (subdir + '.libs/' + LOG_ARCHIVES[name]).encode(), f'share/licenses/{name}/COPYING': b'COPYING'}
                    payload.update({p if name == 'libestr' else 'include/libfastjson/' + p: p.encode() for p in LOG_HEADERS[name]})
                    if profile == 'default':
                        doc = 'README' if name == 'libestr' else 'README.md'
                        payload[f'share/doc/{name}/' + doc] = doc.encode()
                    self.assert_payload(case, payload)
                    self.assertEqual(source_before, {str(p.relative_to(case.source)): p.read_bytes() for p in case.source.rglob('*') if p.is_file()})
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.log_library_commands(case))
                    output = case.source.parent / 'build'
                    self.assertEqual([e['cwd'] for e in events], ([str(case.source.parent / 'prepared')] if name == 'libfastjson' else []) + [str(output)] * 2)
                    for event in events:
                        record = event['environment']
                        self.assertEqual(record['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(record['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(record['LIBS'], '')
                        self.assertEqual(record['MAKEFLAGS'], '')
                        self.assertEqual(record['MFLAGS'], '')
                    if name == 'libfastjson':
                        self.assertFalse((case.source / 'configure').exists())
                        for p in ('configure', 'config.h.in', 'Makefile.in', 'tests/Makefile.in'):
                            self.assertTrue((case.source.parent / 'prepared' / p).is_file())
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(events))

    def test_log_library_rejections(self):
        for name in LOG_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                log_library_inputs(case)
                keys = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE']
                if name == 'libfastjson':
                    keys += ['AUTORECONF']
                for key in keys:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                inputs = [case.source / p for p in LOG_HEADERS[name]]
                inputs += [case.source / p for p in (['configure'] if name == 'libestr' else LOG_BOOTSTRAP)]
                for path in inputs:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                if name == 'libfastjson':
                    prepared = case.source.parent / 'prepared'
                    prepared.mkdir()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    prepared.rmdir()
                run = case.run('configure')
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertNotEqual(case.run('configure').returncode, 0)
                makefile = output / ('src/Makefile' if name == 'libestr' else 'Makefile')
                data = makefile.read_bytes()
                mutations = [(b'LIBS = ', b'LIBS = -lambient ')]
                if name == 'libestr':
                    mutations += [(b'rt_libs = ', b'rt_libs = -lrt')]
                for old, new in mutations:
                    makefile.write_bytes(data.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                makefile.write_bytes(data)
                library = output / ('src/.libs' if name == 'libestr' else '.libs')
                library.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                library.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / p for p in LOG_CONFIG[name]] + [library / LOG_ARCHIVES[name], case.source / 'COPYING']
                required += [case.source / p for p in LOG_HEADERS[name]]
                if name == 'libfastjson':
                    required += [prepared / p for p in LOG_BOOTSTRAP + LOG_HEADERS[name]]
                    required += [library / 'libfastjson-internal.a', output / 'libfastjson-internal.la']
                    required += [prepared / p for p in LOG_GENERATED]
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                doc = case.source / ('README' if name == 'libestr' else 'README.md')
                doc.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

        for generated in LOG_GENERATED:
            with self.subTest(stale=generated), fixture('libfastjson') as case:
                log_library_inputs(case)
                path = case.source / generated
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b'preserve source input')
                self.assertNotEqual(case.run('configure').returncode, 0)
                self.assertFalse(case.events())
                self.assertEqual(path.read_bytes(), b'preserve source input')
                self.assertFalse((case.source.parent / 'build').exists())
        for generated in LOG_GENERATED:
            with self.subTest(missing=generated), fixture('libfastjson') as case:
                log_library_inputs(case)
                self.assertNotEqual(case.run('configure', changes={'FIXTURE_OMIT_OUTPUT': generated}).returncode, 0)
                self.assertEqual(len(case.events()), 1)
                self.assertFalse((case.source.parent / 'build').exists())
                self.assertFalse((case.source / 'configure').exists())

    def test_log_library_failures(self):
        for name in LOG_LIBS:
            trials = [('configure', None), ('build', 'library')]
            if name == 'libfastjson':
                trials.append(('configure', 'configure'))
            for phase, target in trials:
                with self.subTest(name=name, phase=phase, target=target), fixture(name) as case:
                    log_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    change = {'FIXTURE_PARTIAL': str(partial)}
                    if target == 'configure':
                        change['FIXTURE_FAIL_CONFIGURE'] = 'yes'
                    else:
                        change['FIXTURE_EXIT'] = '37'
                    run = case.run(phase, changes=change)
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), (3 if name == 'libfastjson' else 2) if phase == 'build' else 2 if target == 'configure' else 1)
                    library = case.source.parent / 'build' / ('src/.libs' if name == 'libestr' else '.libs') / LOG_ARCHIVES[name]
                    self.assertFalse(library.exists())

    def bsd_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture', '--disable-shared', '--enable-static']
        build = ['-j1', '-C', 'src', 'SHELL=' + case.env['BUILD_SHELL']]
        build += (['SED=' + case.env['SED'], 'all'] if case.package == 'libmd' else ['LIBS=' + case.env['LIBMD_PREFIX'] + '/lib/libmd.a', 'libbsd.la'])
        return [[str(case.source / 'configure'), *common], build]

    def test_bsd_library_previews(self):
        self.check_tool_previews({name: {} for name in BSD_LIBS}, {name: [BSD_ARCHIVES[name]] for name in BSD_LIBS})

    def test_bsd_library_phases(self):
        for name in BSD_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    bsd_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / 'README').unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'LIBS': '-lambient', 'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient', 'PKG_CONFIG': '/ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    payload = {'lib/' + BSD_ARCHIVES[name]: ('src/.libs/' + BSD_ARCHIVES[name]).encode(), f'share/licenses/{name}/COPYING': b'COPYING'}
                    if name == 'libmd':
                        payload.update({p: p.encode() for p in MD_HEADERS})
                    else:
                        payload.update({'include/' + p: ('include/' + p).encode() for p in BSD_HEADERS})
                        payload['include/bsd/sys/cdefs.h'] = b'#define LIBBSD_SYS_TIME_BITS 64\n#define LIBBSD_SYS_HAS_TIME64 1\n'
                        self.assertEqual((case.source / 'include/bsd/sys/cdefs.h').read_bytes(), BSD_CDEFS)
                    if profile == 'default':
                        payload[f'share/doc/{name}/README'] = b'README'
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.bsd_library_commands(case))
                    self.assertEqual([e['cwd'] for e in events], [str(case.source.parent / 'build')] * 2)
                    for index, event in enumerate(events):
                        record = event['environment']
                        self.assertEqual(record['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(record['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(record['MAKEFLAGS'], '')
                        self.assertEqual(record['MFLAGS'], '')
                        if name == 'libmd':
                            self.assertEqual(record['LIBS'], '')
                            self.assertEqual(record['SED'], case.env['SED'])
                        else:
                            self.assertEqual(record['LIBS'], case.env['LIBMD_PREFIX'] + '/lib/libmd.a')
                            self.assertEqual(record['CPPFLAGS'], case.env['CPPFLAGS'] + (' -I' + case.env['LIBMD_PREFIX'] + '/include' if index == 0 else ''))
                            self.assertEqual(record['PKG_CONFIG'], 'false')
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)
        with fixture('libbsd') as case:
            bsd_library_inputs(case)
            self.assertEqual(case.run('configure').returncode, 0)
            output = case.source.parent / 'build'
            config = output / 'config.h'
            config.write_bytes(config.read_bytes().replace(b' 1\n', b' 0\n').replace(b'TIME_BITS 64', b'TIME_BITS 32'))
            (output / 'include/Makefile').write_bytes(b'LIBBSD_SYS_TIME_BITS = 32\nLIBBSD_SYS_HAS_TIME64 = 0\n')
            for paths in BSD_OPTIONAL_HEADERS.values():
                for p in paths:
                    (case.source / 'include' / p).unlink()
            self.assertEqual(case.run('build').returncode, 0)
            run = case.run('stage-install', changes={'ORIGINS_DOCS': 'no'})
            self.assertEqual(run.returncode, 0, run.stderr)
            expected = set(BSD_HEADERS) - {p for paths in BSD_OPTIONAL_HEADERS.values() for p in paths}
            actual = {str(p.relative_to(case.stage / 'usr/include')) for p in (case.stage / 'usr/include').rglob('*') if p.is_file()}
            self.assertEqual(actual, expected)
            self.assertEqual((case.stage / 'usr/include/bsd/sys/cdefs.h').read_bytes(), b'#define LIBBSD_SYS_TIME_BITS 32\n#define LIBBSD_SYS_HAS_TIME64 0\n')

    def test_bsd_library_rejections(self):
        for name in BSD_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                bsd_library_inputs(case)
                keys = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS', 'BUILD_TRIPLE', 'HOST_TRIPLE']
                keys += ['SED'] if name == 'libmd' else ['LIBMD_PREFIX']
                for key in keys:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                inputs = [case.source / 'configure']
                if name == 'libmd':
                    inputs += [case.source / p for p in MD_HEADERS + MD_HELPERS]
                else:
                    prefix = Path(case.env['LIBMD_PREFIX'])
                    self.assertEqual(case.run('configure', changes={'LIBMD_PREFIX': 'relative'}).returncode, 64)
                    linked = case.root / 'linked-md'
                    linked.symlink_to(prefix, target_is_directory=True)
                    self.assertNotEqual(case.run('configure', changes={'LIBMD_PREFIX': str(linked)}).returncode, 0)
                    inputs += [prefix / 'include/md5.h', prefix / 'include/sha2.h', prefix / 'lib/libmd.a']
                for path in inputs:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                makefile = output / 'src/Makefile'
                data = makefile.read_bytes()
                mutations = [(b'LIBS = ', b'LIBS = -lambient ')]
                if name == 'libmd':
                    mutations += [(b'SED = ', b'SED = /ambient/')]
                else:
                    mutations += [(b'MD5_LIBS = ', b'MD5_LIBS = -lmd'), (b'LIBBSD_LIBS = ', b'LIBBSD_LIBS = -lambient'), (b'CPPFLAGS = ', b'CPPFLAGS = -I/ambient ')]
                for old, new in mutations:
                    makefile.write_bytes(data.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                makefile.write_bytes(data)
                if name == 'libbsd':
                    config = output / 'config.h'
                    data = config.read_bytes()
                    for old, new in [(b'LIBBSD_ABI_MD5 1', b'LIBBSD_ABI_MD5 2'), (b'LIBBSD_ABI_ERR_H 1', b'LIBBSD_ABI_ERR_H 0\n#define LIBBSD_ABI_ERR_H 1'), (b'LIBBSD_SYS_TIME_BITS 64', b'LIBBSD_SYS_TIME_BITS 16'), (b'LIBBSD_SYS_HAS_TIME64 1', b'LIBBSD_SYS_HAS_TIME64 2')]:
                        config.write_bytes(data.replace(old, new))
                        self.assertNotEqual(case.run('build').returncode, 0)
                    config.write_bytes(data)
                    times = output / 'include/Makefile'
                    data = times.read_bytes()
                    times.write_bytes(data.replace(b'= 64', b'= 32'))
                    self.assertNotEqual(case.run('build').returncode, 0)
                    times.write_bytes(data)
                library = output / 'src/.libs'
                library.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                library.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / p for p in BSD_CONFIG[name]] + [library / BSD_ARCHIVES[name], case.source / 'COPYING']
                required += [case.source / p for p in MD_HEADERS + MD_HELPERS] if name == 'libmd' else [case.source / 'include' / p for p in BSD_HEADERS]
                if name == 'libbsd':
                    required += [prefix / 'include/md5.h', prefix / 'include/sha2.h', prefix / 'lib/libmd.a']
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                (case.source / 'README').unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_bsd_library_failures(self):
        for name in BSD_LIBS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    bsd_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                    self.assertFalse((case.source.parent / 'build/src/.libs' / BSD_ARCHIVES[name]).exists())

    def cli_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture',
                  '--disable-shared', '--enable-static']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'popt':
            return [[str(case.source / 'configure'), *common, '--disable-nls', '--disable-ld-version-script',
                     '--with-libiconv-prefix=' + case.env['ICONV_PREFIX']],
                    ['-j1', '-C', 'src', shell, 'libpopt_la_LDFLAGS=-no-undefined ' + case.env['ICONV_PREFIX'] + '/lib/libiconv.a -version-info 0:2:0', 'libpopt.la']]
        return [[str(case.source / 'configure'), *common, 'SHELL=/bin/sh'],
                ['-j1', '-C', 'gl/lib', shell, 'all'],
                ['-j1', '-C', 'lib', shell, 'libpipeline.la']]

    def test_cli_library_previews(self):
        self.check_tool_previews({name: {} for name in CLI_LIBS},
                                 {name: [CLI_ARCHIVES[name]] for name in CLI_LIBS})

    def test_cli_library_phases(self):
        for name in CLI_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    cli_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / CLI_READMES[name]).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'LIBS': '-lambient',
                                                     'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient', 'PKG_CONFIG': '/ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    output = case.source.parent / 'build'
                    subdir = 'src' if name == 'popt' else 'lib'
                    payload = {'lib/' + CLI_ARCHIVES[name]: (subdir + '/.libs/' + CLI_ARCHIVES[name]).encode(),
                               'include/' + Path(CLI_HEADERS[name]).name: CLI_HEADERS[name].encode(),
                               f'share/licenses/{name}/COPYING': b'COPYING'}
                    if profile == 'default':
                        payload[f'share/doc/{name}/' + CLI_READMES[name]] = CLI_READMES[name].encode()
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.cli_library_commands(case))
                    self.assertEqual([e['cwd'] for e in events], [str(output)] * len(events))
                    for event in events:
                        record = event['environment']
                        self.assertEqual(record['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(record['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        for key in ('MAKEFLAGS', 'MFLAGS', 'LIBS'):
                            self.assertEqual(record[key], '')
                        if name == 'libpipeline':
                            self.assertEqual(record['PKG_CONFIG'], 'false')
                    if name == 'libpipeline':
                        for path in ('gl/lib/libgnu.la', 'gl/lib/.libs/libgnu.a'):
                            self.assertEqual((output / path).read_bytes(), path.encode())
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(events))

    def test_cli_library_rejections(self):
        for name in CLI_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                cli_library_inputs(case)
                keys = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                        'BUILD_TRIPLE', 'HOST_TRIPLE'] + (['ICONV_PREFIX'] if name == 'popt' else [])
                for key in keys:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                inputs = [case.source / 'configure', case.source / CLI_HEADERS[name]]
                if name == 'popt':
                    prefix = Path(case.env['ICONV_PREFIX'])
                    self.assertEqual(case.run('configure', changes={'ICONV_PREFIX': 'relative'}).returncode, 64)
                    linked = case.root / 'linked-iconv'
                    linked.symlink_to(prefix, target_is_directory=True)
                    self.assertNotEqual(case.run('configure', changes={'ICONV_PREFIX': str(linked)}).returncode, 0)
                    inputs += [prefix / 'include/iconv.h', prefix / 'lib/libiconv.a']
                for path in inputs:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    path.unlink()
                    path.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                config = output / 'config.h'
                data = config.read_bytes()
                config.write_bytes(data.replace(b'HAVE_ICONV 1', b'HAVE_ICONV 0') if name == 'popt'
                                   else data.replace(b'/bin/sh', b'/private/wrapper'))
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(len(case.events()), 1)
                config.write_bytes(data)
                if name == 'popt':
                    makefile = output / 'src/Makefile'
                    data = makefile.read_bytes()
                    for old, new in [(b'LIBICONV = ', b'LIBICONV = /ambient/'),
                                     (b'LTLIBINTL = ', b'LTLIBINTL = -lintl'), (b'LIBS = ', b'LIBS = -lambient')]:
                        makefile.write_bytes(data.replace(old, new))
                        self.assertNotEqual(case.run('build').returncode, 0)
                        self.assertEqual(len(case.events()), 1)
                    makefile.write_bytes(data)
                subdir = 'src' if name == 'popt' else 'lib'
                library_dir = output / subdir / '.libs'
                stale = [library_dir] if name == 'popt' else [library_dir, output / 'gl/lib/.libs', output / 'gl/lib/libgnu.la']
                for path in stale:
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                    path.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / p for p in CLI_CONFIG[name]] + [library_dir / CLI_ARCHIVES[name],
                            case.source / CLI_HEADERS[name], case.source / 'COPYING']
                if name == 'popt':
                    required += [prefix / 'include/iconv.h', prefix / 'lib/libiconv.a']
                else:
                    required += [output / 'gl/lib/libgnu.la', output / 'gl/lib/.libs/libgnu.a']
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                (case.source / CLI_READMES[name]).unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_cli_library_failures(self):
        for name in CLI_LIBS:
            trials = [('configure', None), ('build', 'src' if name == 'popt' else 'gl/lib')]
            if name == 'libpipeline':
                trials.append(('build', 'lib'))
            for phase, directory in trials:
                with self.subTest(name=name, phase=phase, directory=directory), fixture(name) as case:
                    cli_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    change = {'FIXTURE_PARTIAL': str(partial)}
                    change.update({'FIXTURE_EXIT': '37'} if phase == 'configure' else {'FIXTURE_FAIL_DIRECTORY': directory})
                    run = case.run(phase, changes=change)
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 3 if directory == 'lib' else 2)
                    output = case.source.parent / 'build'
                    self.assertFalse((output / ('src' if name == 'popt' else 'lib') / '.libs' / CLI_ARCHIVES[name]).exists())
                    if directory == 'lib':
                        self.assertTrue((output / 'gl/lib/libgnu.la').is_file())
                        self.assertTrue((output / 'gl/lib/.libs/libgnu.a').is_file())

    def web_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture',
                  '--disable-shared', '--enable-static']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'libpsl':
            runtime = ' '.join(case.env[key] + '/lib/' + archive for key, archive in (
                ('IDN2_PREFIX', 'libidn2.a'), ('UNISTRING_PREFIX', 'libunistring.a'), ('ICONV_PREFIX', 'libiconv.a')))
            return [[str(case.source / 'configure'), *common, '--disable-nls', '--disable-man',
                     '--disable-gtk-doc', '--enable-runtime=libidn2', '--enable-builtin',
                     '--with-libiconv-prefix=' + case.env['ICONV_PREFIX'],
                     '--with-libunistring-prefix=' + case.env['UNISTRING_PREFIX']],
                    ['-j1', '-C', 'src', shell, 'runtime_LIBS=' + runtime, '-o', 'suffixes_dafsa.h', 'libpsl.la']]
        return [[str(case.source / 'configure'), *common, '--without-python', '--without-crypto', '--without-plugins'],
                ['-j1', '-C', 'libxslt', shell, 'libxslt.la']]

    def test_web_library_previews(self):
        self.check_tool_previews({name: {} for name in WEB_LIBS},
                                 {name: [name + '.a'] for name in WEB_LIBS})

    def test_web_library_phases(self):
        for name in WEB_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    web_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / 'README.md').unlink()
                    release = {p: (case.source / p).read_bytes() for p in PSL_DATA} if name == 'libpsl' else {}
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'MAKEFLAGS': 'ambient',
                                                     'MFLAGS': 'ambient', 'PKG_CONFIG': '/ambient', 'XML_CONFIG': '/ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    output = case.source.parent / 'build'
                    if name == 'libpsl':
                        payload = {'lib/libpsl.a': b'src/.libs/libpsl.a', 'include/libpsl.h': b'include/libpsl.h'}
                        for p in WEB_NOTICES[name]:
                            payload['share/licenses/libpsl/' + Path(p).name] = p.encode()
                        for p, data in release.items():
                            self.assertEqual((output / p).read_bytes(), data)
                            self.assertEqual((case.source / p).read_bytes(), data)
                    else:
                        payload = {'lib/libxslt.a': b'libxslt/.libs/libxslt.a',
                                   'include/libxslt/xsltconfig.h': b'libxslt/xsltconfig.h',
                                   'share/licenses/libxslt/copyright.txt': b'Copyright'}
                        payload.update({'include/' + p: p.encode() for p in XSLT_HEADERS})
                    if profile == 'default':
                        payload[f'share/doc/{name}/README.md'] = b'README.md'
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([e['argv'] for e in events], self.web_library_commands(case))
                    self.assertEqual([e['cwd'] for e in events], [str(output)] * 2)
                    for event in events:
                        record = event['environment']
                        self.assertEqual(record['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(record['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(record['MAKEFLAGS'], '')
                        self.assertEqual(record['MFLAGS'], '')
                        self.assertEqual(record['PKG_CONFIG'], 'false')
                        if name == 'libpsl':
                            self.assertEqual(record['LIBS'], '')
                            self.assertEqual(record['LIBIDN2_CFLAGS'], '-I' + case.env['IDN2_PREFIX'] + '/include')
                            self.assertEqual(record['LIBIDN2_LIBS'], events[1]['argv'][4].removeprefix('runtime_LIBS='))
                        else:
                            self.assertEqual(record['XML_CONFIG'], 'false')
                            self.assertEqual(record['LIBXML_CFLAGS'], '-I' + case.env['LIBXML2_PREFIX'] + '/include/libxml2 -DLIBXML_STATIC')
                            self.assertEqual(record['LIBXML_LIBS'], case.env['LIBXML2_PREFIX'] + '/lib/libxml2.a')
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)

    def test_web_library_rejections(self):
        for name in WEB_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                web_library_inputs(case)
                prefixes = ['IDN2_PREFIX', 'UNISTRING_PREFIX', 'ICONV_PREFIX'] if name == 'libpsl' else ['LIBXML2_PREFIX']
                for key in ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                            'BUILD_TRIPLE', 'HOST_TRIPLE', *prefixes]:
                    self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                for key in prefixes:
                    prefix = Path(case.env[key])
                    self.assertEqual(case.run('configure', changes={key: 'relative'}).returncode, 64)
                    link = case.root / ('linked-' + key)
                    link.symlink_to(prefix, target_is_directory=True)
                    self.assertNotEqual(case.run('configure', changes={key: str(link)}).returncode, 0)
                    for path in [p for p in prefix.rglob('*') if p.is_file()]:
                        data = path.read_bytes()
                        path.unlink()
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        path.unlink()
                        path.write_bytes(data)
                if name == 'libpsl':
                    for p in [*PSL_DATA, 'list/public_suffix_list.dat', 'include/libpsl.h']:
                        path = case.source / p
                        data = path.read_bytes()
                        path.unlink()
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        path.unlink()
                        path.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                makefile = output / ('src/Makefile' if name == 'libpsl' else 'libxslt/Makefile')
                data = makefile.read_bytes()
                substitutions = [(b'LIBICONV = ', b'LIBICONV = /ambient/'),
                                 (b'LIBUNISTRING = ', b'LIBUNISTRING = /ambient/'),
                                 (b'LIBIDN2_LIBS = ', b'LIBIDN2_LIBS = /ambient/'),
                                 (b'runtime_CFLAGS = ', b'runtime_CFLAGS = -I/ambient '),
                                 (b'LTLIBINTL = ', b'LTLIBINTL = -lintl')] if name == 'libpsl' else [
                                     (b'LIBXML_LIBS = ', b'LIBXML_LIBS = /ambient/'),
                                     (b'LIBXML_CFLAGS = ', b'LIBXML_CFLAGS = -I/ambient '),
                                     (b'WITH_MODULES = 0', b'WITH_MODULES = 1')]
                for old, new in substitutions:
                    makefile.write_bytes(data.replace(old, new))
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                makefile.write_bytes(data)
                if name == 'libpsl':
                    for p in [*PSL_DATA, 'include/libpsl.h']:
                        path = output / p
                        data = path.read_bytes()
                        path.write_bytes(b'changed release data')
                        self.assertNotEqual(case.run('build').returncode, 0)
                        self.assertEqual(len(case.events()), 1)
                        path.write_bytes(data)
                    cfg = output / 'config.h'
                    data = cfg.read_bytes()
                    for key in (b'WITH_LIBIDN2', b'ENABLE_BUILTIN'):
                        cfg.write_bytes(data.replace(key + b' 1', key + b' 0'))
                        self.assertNotEqual(case.run('build').returncode, 0)
                    cfg.write_bytes(data)
                library = output / ('src/.libs' if name == 'libpsl' else 'libxslt/.libs')
                library.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                library.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / p for p in WEB_CONFIG[name]]
                required += [library / (name + '.a')]
                required += [case.source / p for p in WEB_NOTICES[name]]
                required += ([output / p for p in PSL_DATA] + [case.source / p for p in [*PSL_DATA, 'include/libpsl.h']]
                             if name == 'libpsl' else [case.source / p for p in XSLT_HEADERS])
                for path in dict.fromkeys(required):
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                (case.source / 'README.md').unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name / 'usr').exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_web_library_failures(self):
        for name in WEB_LIBS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    web_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                    self.assertFalse((case.source.parent / 'build' / ('src' if name == 'libpsl' else 'libxslt') / '.libs' / (name + '.a')).exists())

    def idn_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture',
                  '--disable-shared', '--enable-static', '--disable-nls', '--disable-doc',
                  '--with-libiconv-prefix=' + case.env['ICONV_PREFIX'],
                  '--with-libunistring-prefix=' + case.env['UNISTRING_PREFIX']]
        providers = ['LTLIBICONV=' + case.env['ICONV_PREFIX'] + '/lib/libiconv.a',
                     'LTLIBUNISTRING=' + case.env['UNISTRING_PREFIX'] + '/lib/libunistring.a']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        return [[str(case.source / 'configure'), *common],
                ['-j1', '-C', 'gl', shell, *providers, 'all'],
                ['-j1', '-C', 'unistring', shell, *providers, 'all'],
                ['-j1', '-C', 'lib', shell, *providers, '-o', 'data.c', '-o', 'tr46map_data.c', 'libidn2.la']]

    def test_idn_previews(self):
        self.check_tool_previews({'libidn2': {}}, {'libidn2': ['libidn2.a']})

    def test_idn_phases(self):
        for profile in ('default', 'lean'):
            with self.subTest(profile=profile), fixture('libidn2') as case:
                idn_inputs(case)
                env = self.plan('base/libidn2', '--profile', profile)['selection']['environment']
                if profile == 'lean':
                    (case.source / 'README').unlink()
                tables = {n: (case.source / n).read_bytes() for n in IDN_TABLES + IDN_DATA}
                for phase in ('patch', 'configure', 'build', 'stage-install'):
                    run = case.run(phase, changes={**env, 'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient', 'CONFIG_SITE': '/ambient'})
                    self.assertEqual(run.returncode, 0, run.stderr)
                    if phase == 'configure' and profile == 'lean':
                        makefile = case.source.parent / 'build/lib/Makefile'
                        text = makefile.read_text()
                        line = 'LIBUNISTRING = ' + case.env['UNISTRING_PREFIX'] + '/lib/libunistring.a'
                        makefile.write_text(text.replace(line, line + ' ' + case.env['ICONV_PREFIX'] + '/lib/libiconv.a'))
                payload = {'lib/libidn2.a': b'lib/.libs/libidn2.a', 'include/idn2.h': b'lib/idn2.h'}
                for notice in IDN_NOTICES:
                    payload['share/licenses/libidn2/' + notice] = notice.encode()
                if profile == 'default':
                    payload['share/doc/libidn2/README'] = b'README'
                self.assert_payload(case, payload)
                output = case.source.parent / 'build'
                events = case.events()
                self.assertEqual([e['argv'] for e in events], self.idn_commands(case))
                self.assertEqual([e['cwd'] for e in events], [str(output)] * 4)
                for event in events:
                    self.assertEqual(event['environment']['LIBS'], '')
                    self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                    self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                    self.assertEqual(event['environment']['MAKEFLAGS'], '')
                    self.assertEqual(event['environment']['MFLAGS'], '')
                for name, data in tables.items():
                    self.assertEqual((case.source / name).read_bytes(), data)
                for name in IDN_TABLES:
                    self.assertEqual((output / name).read_bytes(), tables[name])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                self.assertEqual(len(case.events()), 4)

    def test_idn_rejections(self):
        with fixture('libidn2') as case:
            idn_inputs(case)
            for binding in ('BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                            'BUILD_TRIPLE', 'HOST_TRIPLE', 'ICONV_PREFIX', 'UNISTRING_PREFIX'):
                self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
            for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'}, {'CC': 'relative'}):
                self.assertEqual(case.run('configure', changes=change).returncode, 64)
            for binding in ('ICONV_PREFIX', 'UNISTRING_PREFIX'):
                self.assertEqual(case.run('configure', changes={binding: 'relative'}).returncode, 64)
                link = case.root / ('linked-' + binding)
                link.symlink_to(case.env[binding], target_is_directory=True)
                self.assertEqual(case.run('configure', changes={binding: str(link)}).returncode, 64)
                for file in Path(case.env[binding]).glob('*/*'):
                    data = file.read_bytes()
                    file.unlink()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    file.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    file.unlink()
                    file.write_bytes(data)
            for name in IDN_TABLES + IDN_DATA:
                path = case.source / name
                data = path.read_bytes()
                path.unlink()
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('configure').returncode, 0)
                path.unlink()
                path.write_bytes(data)
            self.assertFalse(case.events())
            output = case.source.parent / 'build'
            output.mkdir()
            self.assertNotEqual(case.run('configure').returncode, 0)
            output.rmdir()
            self.assertEqual(case.run('configure').returncode, 0)
            self.assertNotEqual(case.run('configure').returncode, 0)
            makefile = output / 'lib/Makefile'
            data = makefile.read_bytes()
            for old, new in [(b'LIBICONV = ', b'LIBICONV = /ambient/'),
                             (b'LIBUNISTRING = ', b'LIBUNISTRING = /ambient/'),
                             (b'HAVE_LIBUNISTRING = yes', b'HAVE_LIBUNISTRING = no'),
                             (b'LTLIBINTL = ', b'LTLIBINTL = -lintl')]:
                makefile.write_bytes(data.replace(old, new))
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(len(case.events()), 1)
            makefile.write_bytes(data)
            header = case.source / 'lib/idn2.h'
            data = header.read_bytes()
            header.write_bytes(b'wrong configuration')
            self.assertNotEqual(case.run('build').returncode, 0)
            header.write_bytes(data)
            for name in [*IDN_TABLES, 'gl/.libs', 'unistring/.libs', 'lib/.libs']:
                path = output / name
                path.write_bytes(b'preserve')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(path.read_bytes(), b'preserve')
                path.unlink()
                path.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertTrue(path.is_symlink())
                path.unlink()
            self.assertEqual(case.run('build').returncode, 0)
            for name in IDN_TABLES:
                path = output / name
                data = path.read_bytes()
                path.write_bytes(b'changed table')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                path.write_bytes(data)
            required = [output / p for p in IDN_CONFIG + IDN_TABLES + ['gl/libgnu.la', 'gl/.libs/libgnu.a', 'unistring/libunistring.la', 'unistring/.libs/libunistring.a', 'lib/.libs/libidn2.a']]
            required += [case.source / p for p in IDN_NOTICES + IDN_TABLES + IDN_DATA + ['lib/idn2.h']]
            for path in required:
                data = path.read_bytes()
                path.unlink()
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse(case.stage.exists())
                path.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse(case.stage.exists())
                path.unlink()
                path.write_bytes(data)
            (case.source / 'README').unlink()
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            self.assertFalse(case.stage.exists())
            self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
            case.stage.parent.symlink_to(case.source)
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse((case.source / 'libidn2').exists())
            case.stage.parent.unlink()
            case.stage.mkdir(parents=True)
            (case.stage / 'partial').write_bytes(b'preserve')
            self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_idn_failures(self):
        for phase in ('configure', 'build'):
            with self.subTest(phase=phase), fixture('libidn2') as case:
                idn_inputs(case)
                if phase == 'build':
                    self.assertEqual(case.run('configure').returncode, 0)
                partial = case.source / 'partial'
                run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                self.assertEqual(run.returncode, 37, run.stderr)
                self.assertEqual(partial.read_bytes(), b'partial')
                self.assertFalse(case.stage.exists())
                self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                self.assertFalse((case.source.parent / 'build/lib/.libs/libidn2.a').exists())
        for directory, target, before in [('unistring', 'all', 3), ('lib', 'libidn2.la', 4)]:
            with self.subTest(directory=directory), fixture('libidn2') as case:
                idn_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                run = case.run('build', changes={'FIXTURE_FAIL_DIRECTORY': directory})
                self.assertEqual(run.returncode, 37, run.stderr)
                self.assertEqual(len(case.events()), before)
                self.assertFalse(case.stage.exists())
                self.assertTrue((case.source.parent / 'build/gl/libgnu.la').is_file())
                self.assertFalse((case.source.parent / 'build/lib/.libs/libidn2.a').exists())

    def unicode_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture',
                  '--disable-shared', '--enable-static']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'libiconv':
            return [[str(case.source / 'configure'), *common],
                    ['-j1', shell, 'lib/localcharset.h'], ['-j1', '-C', 'lib', shell, 'libiconv.la']]
        prefix = case.env['ICONV_PREFIX']
        return [[str(case.source / 'configure'), *common, '--with-libiconv-prefix=' + prefix],
                ['-j1', '-C', 'lib', shell, 'LTLIBICONV=' + prefix + '/lib/libiconv.a', 'all']]

    def test_unicode_library_previews(self):
        self.check_tool_previews({name: {} for name in UNICODE_LIBS},
                                 {name: [lib] for name, lib in UNICODE_ARCHIVES.items()})

    def test_unicode_library_phases(self):
        for name in UNICODE_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    unicode_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / 'README').unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'MAKEFLAGS': 'ambient',
                                                     'MFLAGS': 'ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    archive = UNICODE_ARCHIVES[name]
                    payload = {'lib/' + archive: ('lib/.libs/' + archive).encode()}
                    if name == 'libiconv':
                        payload['include/iconv.h'] = b'include/iconv.h.inst'
                    else:
                        for header in UNICODE_TOP_HEADERS + UNICODE_SUB_HEADERS + UNICODE_SOURCE_HEADERS:
                            payload['include/' + header.removeprefix('lib/')] = header.encode()
                    for notice in UNICODE_NOTICES[name]:
                        dest = 'libcharset-COPYING.LIB' if '/' in notice else notice
                        payload[f'share/licenses/{name}/{dest}'] = notice.encode()
                    if profile == 'default':
                        payload[f'share/doc/{name}/README'] = b'README'
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([event['argv'] for event in events], self.unicode_library_commands(case))
                    self.assertEqual([event['cwd'] for event in events], [str(case.source.parent / 'build')] * len(events))
                    for event in events:
                        self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(event['environment']['MAKEFLAGS'], '')
                        self.assertEqual(event['environment']['MFLAGS'], '')
                        if name == 'libunistring':
                            self.assertEqual(event['environment']['ICONV_PREFIX'], case.env['ICONV_PREFIX'])
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(events))

    def test_unicode_library_rejections(self):
        for name in UNICODE_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                unicode_library_inputs(case)
                bindings = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                            'BUILD_TRIPLE', 'HOST_TRIPLE']
                if name == 'libunistring':
                    bindings += ['ICONV_PREFIX']
                for binding in bindings:
                    self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'},
                               {'BUILD_SHELL': 'relative'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                linked = case.root / 'linked-tool'
                linked.symlink_to(case.tool)
                self.assertEqual(case.run('configure', changes={'BUILD_SHELL': str(linked)}).returncode, 64)
                if name == 'libunistring':
                    prefix = Path(case.env['ICONV_PREFIX'])
                    self.assertEqual(case.run('configure', changes={'ICONV_PREFIX': 'relative'}).returncode, 64)
                    linked = case.root / 'linked-iconv'
                    linked.symlink_to(prefix, target_is_directory=True)
                    self.assertEqual(case.run('configure', changes={'ICONV_PREFIX': str(linked)}).returncode, 64)
                    for file in [prefix / 'include/iconv.h', prefix / 'lib/libiconv.a']:
                        data = file.read_bytes()
                        file.unlink()
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        file.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        file.unlink()
                        file.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                if name == 'libunistring':
                    makefile = output / 'lib/Makefile'
                    data = makefile.read_bytes()
                    for wrong in ('LIBICONV =\n', 'LIBICONV = /ambient/libiconv.a\n', 'LIBICONV = ' + case.env['ICONV_PREFIX'] + '/lib/libiconv.so\n'):
                        makefile.write_text(wrong)
                        self.assertNotEqual(case.run('build').returncode, 0)
                        self.assertEqual(len(case.events()), 1)
                    makefile.write_bytes(data)
                stale = ['lib/localcharset.h', 'lib/libcharset.h', 'lib/libcharset.a',
                         'lib/.libs', 'libcharset/lib/.libs'] if name == 'libiconv' else [
                             *UNICODE_TOP_HEADERS, *UNICODE_SUB_HEADERS[:3], 'lib/.libs']
                for file in stale:
                    path = output / file
                    path.write_bytes(b'preserve')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(path.read_bytes(), b'preserve')
                    path.unlink()
                    path.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertTrue(path.is_symlink())
                    path.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / file for file in UNICODE_CONFIG[name]]
                required += [output / 'lib/.libs' / UNICODE_ARCHIVES[name]]
                if name == 'libiconv':
                    required += [output / file for file in ('lib/localcharset.h', 'lib/libcharset.h', 'lib/libcharset.a')]
                else:
                    required += [output / file for file in UNICODE_TOP_HEADERS + UNICODE_SUB_HEADERS]
                    required += [case.source / file for file in UNICODE_SOURCE_HEADERS]
                required += [case.source / file for file in UNICODE_NOTICES[name]]
                for path in dict.fromkeys(required):
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'toybox')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                (case.source / 'README').unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'), 'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name).exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')

    def test_unicode_library_failures(self):
        for name in UNICODE_LIBS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    unicode_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                    self.assertFalse((case.source.parent / 'build/lib/.libs' / UNICODE_ARCHIVES[name]).exists())
        with fixture('libiconv') as case:
            unicode_library_inputs(case)
            self.assertEqual(case.run('configure').returncode, 0)
            run = case.run('build', changes={'FIXTURE_FAIL_TARGET': 'libiconv.la'})
            self.assertEqual(run.returncode, 37, run.stderr)
            self.assertEqual(len(case.events()), 3)
            self.assertTrue((case.source.parent / 'build/lib/libcharset.a').is_file())
            self.assertFalse((case.source.parent / 'build/lib/.libs/libiconv.a').exists())
            self.assertFalse(case.stage.exists())

    def arithmetic_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture',
                  '--disable-shared', '--enable-static']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'gmp':
            return [[str(case.source / 'configure'), *common, '--disable-cxx', '--disable-assembly', '--disable-fat'],
                    ['-j1', shell, 'SUBDIRS=mpn mpz mpq mpf printf scanf rand', 'all']]
        dependencies = ['--with-gmp=' + case.env['GMP_PREFIX']]
        if case.package == 'libmpc':
            dependencies += ['--with-mpfr=' + case.env['MPFR_PREFIX']]
        return [[str(case.source / 'configure'), *common, *dependencies],
                ['-j1', '-C', 'src', shell, 'all' if case.package == 'mpfr' else 'libmpc.la']]

    def test_arithmetic_library_previews(self):
        self.check_tool_previews({name: {} for name in ARITHMETIC_LIBS},
                                 {name: [lib] for name, lib in ARITHMETIC_ARCHIVES.items()})

    def test_arithmetic_library_phases(self):
        for name in ARITHMETIC_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    arithmetic_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / 'README').unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient', 'MAKEFLAGS': 'ambient',
                                                     'MFLAGS': 'ambient', 'ABI': 'ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    output = case.source.parent / 'build'
                    archive = ARITHMETIC_ARCHIVES[name]
                    relative = '.libs/' + archive if name == 'gmp' else 'src/.libs/' + archive
                    payload = {'lib/' + archive: relative.encode()}
                    for header in ARITHMETIC_HEADERS[name]:
                        payload['include/' + header.split('/')[-1]] = header.encode()
                    for notice in ARITHMETIC_NOTICES[name]:
                        payload[f'share/licenses/{name}/{notice}'] = notice.encode()
                    if profile == 'default':
                        payload[f'share/doc/{name}/README'] = b'README'
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([event['argv'] for event in events], self.arithmetic_library_commands(case))
                    self.assertEqual([event['cwd'] for event in events], [str(output)] * 2)
                    for event in events:
                        self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(event['environment']['MAKEFLAGS'], '')
                        self.assertEqual(event['environment']['MFLAGS'], '')
                        if name == 'gmp':
                            self.assertEqual(event['environment']['ABI'], '64')
                            for binding in ('CC_FOR_BUILD', 'CPP_FOR_BUILD'):
                                self.assertEqual(event['environment'][binding], case.env[binding])
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)

    def test_arithmetic_library_rejections(self):
        for name in ARITHMETIC_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                arithmetic_library_inputs(case)
                bindings = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                            'BUILD_TRIPLE', 'HOST_TRIPLE']
                if name == 'gmp':
                    bindings += ['CC_FOR_BUILD', 'CPP_FOR_BUILD']
                else:
                    bindings += ['GMP_PREFIX']
                    if name == 'libmpc':
                        bindings += ['MPFR_PREFIX']
                for binding in bindings:
                    self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'},
                               {'BUILD_SHELL': 'relative'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                linked = case.root / 'linked-tool'
                linked.symlink_to(case.tool)
                self.assertEqual(case.run('configure', changes={'BUILD_SHELL': str(linked)}).returncode, 64)
                for binding in ('GMP_PREFIX', 'MPFR_PREFIX'):
                    if binding not in case.env:
                        continue
                    self.assertEqual(case.run('configure', changes={binding: 'relative'}).returncode, 64)
                    prefix = case.root / ('linked-' + binding)
                    prefix.symlink_to(case.env[binding], target_is_directory=True)
                    self.assertEqual(case.run('configure', changes={binding: str(prefix)}).returncode, 64)
                    for directory in ('include', 'lib'):
                        path = Path(case.env[binding]) / directory
                        for file in path.iterdir():
                            data = file.read_bytes()
                            file.unlink()
                            self.assertNotEqual(case.run('configure').returncode, 0)
                            file.symlink_to(case.source / 'absent')
                            self.assertNotEqual(case.run('configure').returncode, 0)
                            file.unlink()
                            file.write_bytes(data)
                self.assertFalse(case.events())
                output = case.source.parent / 'build'
                output.mkdir()
                self.assertNotEqual(case.run('configure').returncode, 0)
                output.rmdir()
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                if name == 'libmpc':
                    for header in ('src/mpc.h', 'src/mpc-impl.h'):
                        path = case.source / header
                        data = path.read_bytes()
                        path.write_bytes(b'wrong configuration')
                        self.assertNotEqual(case.run('build').returncode, 0)
                        self.assertEqual(len(case.events()), 1)
                        path.write_bytes(data)
                artifact = output / ('.libs' if name == 'gmp' else 'src/.libs')
                artifact.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                artifact.unlink()
                if name == 'mpfr':
                    patches = output / 'src/get_patches.c'
                    patches.write_bytes(b'preserve')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(patches.read_bytes(), b'preserve')
                    patches.unlink()
                    patches.symlink_to(case.source / 'absent')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertTrue(patches.is_symlink())
                    patches.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / file for file in ARITHMETIC_CONFIG[name]]
                required += [output / ('.libs/' if name == 'gmp' else 'src/.libs/') / ARITHMETIC_ARCHIVES[name]]
                if name == 'mpfr':
                    required += [output / 'src/get_patches.c']
                if name == 'libmpc':
                    required += [case.source / 'src/mpc.h', case.source / 'src/mpc-impl.h']
                    for header in ('src/mpc.h', 'src/mpc-impl.h'):
                        path = case.source / header
                        data = path.read_bytes()
                        path.write_bytes(b'wrong configuration')
                        self.assertNotEqual(case.run('stage-install').returncode, 0)
                        self.assertFalse(case.stage.exists())
                        path.write_bytes(data)
                required += [case.source / file for file in ARITHMETIC_NOTICES[name]]
                required += [(output if name in ('gmp', 'libmpc') else case.source) / file
                             for file in ARITHMETIC_HEADERS[name]]
                for path in dict.fromkeys(required):
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'toybox')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                manual = case.source / 'README'
                manual.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'),
                                                                        'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name).exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(len(case.events()), 2)

    def test_arithmetic_library_failures(self):
        for name in ARITHMETIC_LIBS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    arithmetic_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                    output = case.source.parent / 'build'
                    self.assertFalse((output / ('.libs/' if name == 'gmp' else 'src/.libs/') /
                                      ARITHMETIC_ARCHIVES[name]).exists())

    def python_library_commands(self, case):
        common = ['--prefix=/usr', '--libdir=/usr/lib', '--build=build-fixture', '--host=target-fixture']
        shell = 'SHELL=' + case.env['BUILD_SHELL']
        if case.package == 'libffi':
            return [[str(case.source / 'configure'), *common, '--disable-shared', '--enable-static',
                     '--disable-docs', '--disable-multi-os-directory'], ['-j1', shell, 'libffi.la']]
        return [['./configure', *common, '--enable-static', '--disable-shared', '--disable-cxx',
                 '--disable-pc', '--disable-doc'], ['-j1', '-C', 'libmpdec', shell, 'libmpdec.a']]

    def test_python_library_previews(self):
        self.check_tool_previews({name: {} for name in PYTHON_LIBS},
                                 {name: [lib] for name, lib in PYTHON_ARCHIVES.items()})

    def test_python_library_phases(self):
        for name in PYTHON_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    python_library_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    manual = 'README.md' if name == 'libffi' else 'README.txt'
                    if profile == 'lean':
                        (case.source / manual).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes={**env, 'CONFIG_SITE': '/ambient',
                                                     'MAKEFLAGS': 'ambient', 'MFLAGS': 'ambient', 'MACHINE': 'ambient'})
                        self.assertEqual(run.returncode, 0, run.stderr)
                    if name == 'libffi':
                        payload = {'lib/libffi.a': b'.libs/libffi.a',
                                   'include/ffi.h': b'include/ffi.h', 'include/ffitarget.h': b'include/ffitarget.h',
                                   'share/licenses/libffi/license.txt': b'LICENSE'}
                    else:
                        payload = {'lib/libmpdec.a': b'libmpdec/libmpdec.a',
                                   'include/mpdecimal.h': b'#define MPD_CONFIG_64 1\n',
                                   'share/licenses/mpdecimal/copyright.txt': b'COPYRIGHT.txt'}
                    if profile == 'default':
                        payload[f'share/doc/{name}/{manual}'] = manual.encode()
                    self.assert_payload(case, payload)
                    events = case.events()
                    self.assertEqual([event['argv'] for event in events], self.python_library_commands(case))
                    expected = case.source.parent / 'build' if name == 'libffi' else case.source
                    self.assertEqual([event['cwd'] for event in events], [str(expected)] * 2)
                    for event in events:
                        self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                        self.assertEqual(event['environment']['CONFIG_SHELL'], case.env['BUILD_SHELL'])
                        self.assertEqual(event['environment']['MAKEFLAGS'], '')
                        self.assertEqual(event['environment']['MFLAGS'], '')
                        if name == 'mpdecimal':
                            self.assertEqual(event['environment']['MACHINE'], 'ansi64')
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)

    def test_python_library_rejections(self):
        for name in PYTHON_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                python_library_inputs(case)
                bindings = ['BUILD_SHELL', 'CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS',
                            'BUILD_TRIPLE', 'HOST_TRIPLE']
                if name == 'libffi':
                    bindings += ['CXX', 'CXXFLAGS']
                    self.assertEqual(case.run('configure', changes={'CXX': 'ambient'}).returncode, 64)
                for binding in bindings:
                    self.assertNotEqual(case.run('configure', omit=(binding,)).returncode, 0)
                for change in ({'ORIGINS_DOCS': 'auto'}, {'HOST_TRIPLE': 'build-fixture'},
                               {'BUILD_SHELL': 'relative'}, {'CC': 'relative'}):
                    self.assertEqual(case.run('configure', changes=change).returncode, 64)
                wrapper = case.root / 'linked-tool'
                wrapper.symlink_to(case.tool)
                self.assertEqual(case.run('configure', changes={'BUILD_SHELL': str(wrapper)}).returncode, 64)
                self.assertFalse(case.events())
                output = case.source.parent / 'build' if name == 'libffi' else case.source
                if name == 'libffi':
                    output.mkdir()
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    output.rmdir()
                else:
                    for file in [*PYTHON_CONFIG[name], 'config.status', 'config.log', 'libmpdec/libmpdec.a']:
                        path = output / file
                        path.write_bytes(b'preserve')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertEqual(path.read_bytes(), b'preserve')
                        path.unlink()
                        path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertTrue(path.is_symlink())
                        path.unlink()
                self.assertFalse(case.events())
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                artifact = output / ('.libs' if name == 'libffi' else 'libmpdec/libmpdec.a')
                artifact.symlink_to(case.source / 'absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                artifact.unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [output / file for file in PYTHON_CONFIG[name]]
                required += [output / ('.libs/libffi.a' if name == 'libffi' else 'libmpdec/libmpdec.a'),
                             case.source / ('LICENSE' if name == 'libffi' else 'COPYRIGHT.txt')]
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'toybox')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                directory = output / ('include' if name == 'libffi' else 'libmpdec')
                actual = directory.with_name(directory.name + '-actual')
                directory.rename(actual)
                directory.symlink_to(actual, target_is_directory=True)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                directory.unlink()
                actual.rename(directory)
                if name == 'mpdecimal':
                    header = directory / 'mpdecimal.h'
                    data = header.read_bytes()
                    header.write_bytes(b'#define MPD_CONFIG_32 1\n')
                    self.assertEqual(case.run('stage-install').returncode, 64)
                    self.assertFalse(case.stage.exists())
                    header.write_bytes(data)
                manual = case.source / ('README.md' if name == 'libffi' else 'README.txt')
                manual.unlink()
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                self.assertNotEqual(case.run('stage-install', changes={'STAGEDIR': str(case.root / 'wrong'),
                                                                        'ORIGINS_DOCS': 'no'}).returncode, 0)
                case.stage.parent.symlink_to(case.source)
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertFalse((case.source / name).exists())
                case.stage.parent.unlink()
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(len(case.events()), 2)

    def test_python_library_failures(self):
        for name in PYTHON_LIBS:
            for phase in ('configure', 'build'):
                with self.subTest(name=name, phase=phase), fixture(name) as case:
                    python_library_inputs(case)
                    if phase == 'build':
                        self.assertEqual(case.run('configure').returncode, 0)
                    partial = case.source / 'partial'
                    run = case.run(phase, changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                    self.assertEqual(run.returncode, 37, run.stderr)
                    self.assertEqual(partial.read_bytes(), b'partial')
                    self.assertFalse(case.stage.exists())
                    self.assertEqual(len(case.events()), 1 if phase == 'configure' else 2)
                    output = case.source.parent / 'build' if name == 'libffi' else case.source
                    self.assertFalse((output / ('.libs/libffi.a' if name == 'libffi' else 'libmpdec/libmpdec.a')).exists())

    def dev_commands(self, case):
        name = case.package
        if name == 'sqlite':
            return [['-DSQLITE_THREADSAFE=1', '-DSQLITE_OMIT_LOAD_EXTENSION=1',
                     '-c', 'sqlite3.c', '-o', 'sqlite3.o'], ['rcs', 'libsqlite3.a', 'sqlite3.o']]
        build = str(case.source.parent / 'build')
        args = ['-S', '.', '-B', build, '-G', 'Ninja',
                '-DCMAKE_TOOLCHAIN_FILE=' + case.env['CMAKE_TOOLCHAIN_FILE'],
                '-DCMAKE_ARCHIVE_OUTPUT_DIRECTORY=' + build + '/out', '-DCMAKE_INSTALL_PREFIX=/usr']
        if name == 'libevent':
            args += ['-DCMAKE_BUILD_TYPE=None', '-DCMAKE_POLICY_VERSION_MINIMUM=3.5',
                     '-DGIT_EXECUTABLE=', '-DEVENT__LIBRARY_TYPE=STATIC']
            args += ['-DEVENT__DISABLE_' + key + '=ON' for key in
                     ('THREAD_SUPPORT', 'OPENSSL', 'BENCHMARK', 'TESTS', 'REGRESS', 'SAMPLES')]
            args += ['-DEVENT__DOXYGEN=OFF', '-DEVENT__HAVE_KQUEUE=OFF']
            target = 'event_static'
        elif name == 'libuv':
            args += ['-DCMAKE_INSTALL_LIBDIR=lib', '-DCMAKE_BUILD_TYPE=None']
            args += ['-D' + key + '=OFF' for key in (
                'LIBUV_BUILD_SHARED BUILD_TESTING LIBUV_BUILD_TESTS LIBUV_BUILD_BENCH '
                'ENABLE_CLANG_TIDY QEMU ASAN MSAN TSAN UBSAN').split()]
            target = 'uv_a'
        elif name == 'pcre2':
            args += ['-DCMAKE_BUILD_TYPE=None', '-DBUILD_SHARED_LIBS=OFF', '-DBUILD_STATIC_LIBS=ON',
                     '-DPCRE2_BUILD_PCRE2_8=ON', '-DPCRE2_BUILD_PCRE2_16=OFF', '-DPCRE2_BUILD_PCRE2_32=OFF',
                     '-DPCRE2_SUPPORT_UNICODE=ON', '-DPCRE2_SUPPORT_JIT=OFF', '-DPCRE2_BUILD_PCRE2GREP=OFF',
                     '-DPCRE2_BUILD_TESTS=OFF', '-DPCRE2_REBUILD_CHARTABLES=OFF', '-DPCRE2_EBCDIC=OFF']
            args += ['-DCMAKE_DISABLE_FIND_PACKAGE_' + key + '=ON' for key in ('BZip2', 'ZLIB', 'Readline', 'Editline')]
            target = 'pcre2-8-static'
        else:
            args += ['-DCMAKE_INSTALL_LIBDIR=lib', '-DCMAKE_BUILD_TYPE=None', '-DBUILD_SHARED_LIBS=OFF',
                     '-DPKG_CONFIG_EXECUTABLE=']
            args += ['-DLIBXML2_WITH_' + key + '=OFF' for key in (
                'PROGRAMS DOCS TESTS PYTHON MODULES ICONV ICU ZLIB THREADS TLS READLINE HISTORY LEGACY HTTP THREAD_ALLOC').split()]
            target = 'LibXml2'
        return [args, ['--build', build, '--parallel', '1', '--target', target]]

    def test_dev_library_previews(self):
        self.check_tool_previews({name: {} for name in DEV_LIBS}, {name: [lib] for name, lib in DEV_ARCHIVES.items()})

    def test_dev_library_phases(self):
        for name in DEV_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    dev_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    if profile == 'lean':
                        (case.source / DEV_DOCS[name]).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    payload = {'lib/' + DEV_ARCHIVES[name]: name.encode()}
                    if name in EVENT_HEADERS:
                        payload.update({path: path.encode() for path in EVENT_HEADERS[name]})
                        licenses = f'share/licenses/{name}/'
                        payload[licenses + 'license.txt'] = b'LICENSE'
                        if name == 'libevent':
                            payload['include/event2/event-config.h'] = b'target header'
                        else:
                            payload[licenses + 'license-extra.txt'] = b'LICENSE-extra'
                            payload[licenses + 'license-docs.txt'] = b'LICENSE-docs'
                            payload[licenses + 'inet-notice.txt'] = INET_NOTICE
                    elif name == 'sqlite':
                        payload.update({'include/' + header: header.encode() for header in ('sqlite3.h', 'sqlite3ext.h')})
                    elif name == 'pcre2':
                        payload.update({'include/pcre2.h': b'target header', 'share/licenses/pcre2/copying.txt': b'COPYING',
                                        'share/licenses/pcre2/licence.md': b'LICENCE.md'})
                    else:
                        payload.update({'include/libxml2/libxml/' + header.split('/')[-1]: header.encode() for header in XML_HEADERS})
                        payload['include/libxml2/libxml/xmlversion.h'] = b'target header'
                        payload['share/licenses/libxml2/copyright.txt'] = b'Copyright'
                        for stem in ('dict', 'list'):
                            payload[f'share/licenses/libxml2/{stem}-notice.txt'] = (
                                '/*\n * Copyright fixture ' + stem + '\n * Permission to use fixture\n */\n').encode()
                    if profile == 'default':
                        payload[f'share/doc/{name}/{DEV_DOCS[name]}'] = DEV_DOCS[name].encode()
                    self.assert_payload(case, payload)
                    self.assertEqual([event['argv'] for event in case.events()], self.dev_commands(case))
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)

    def test_dev_library_rejections(self):
        for name in DEV_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                dev_inputs(case)
                phase = 'build' if name == 'sqlite' else 'configure'
                tools = ('CC', 'AR') if name == 'sqlite' else ('CMAKE', 'CMAKE_TOOLCHAIN_FILE')
                for tool in tools:
                    self.assertNotEqual(case.run(phase, omit=(tool,)).returncode, 0)
                self.assertEqual(case.run(phase, changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                self.assertFalse(case.events())
                if name == 'pcre2':
                    for file in ('src/pcre2.h', 'src/config.h'):
                        path = case.source / file
                        path.write_bytes(b'preserve')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertEqual(path.read_bytes(), b'preserve')
                        path.unlink()
                        path.symlink_to(case.source / 'absent')
                        self.assertNotEqual(case.run('configure').returncode, 0)
                        self.assertTrue(path.is_symlink())
                        path.unlink()
                    self.assertFalse(case.events())
                self.assertEqual(case.run('configure').returncode, 0)
                build = case.source.parent / 'build'
                if name != 'sqlite':
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    (build / 'out').symlink_to(case.source)
                    self.assertNotEqual(case.run('build').returncode, 0)
                    (build / 'out').unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = {'libevent': ['LICENSE', 'include/event.h', 'include/event2/event.h'],
                            'libuv': ['LICENSE', 'LICENSE-extra', 'LICENSE-docs', 'src/inet.c',
                                      'include/uv.h', 'include/uv/tree.h'],
                            'sqlite': ['sqlite3.o', 'libsqlite3.a', 'sqlite3.h', 'sqlite3ext.h'],
                            'pcre2': ['COPYING', 'LICENCE.md'],
                            'libxml2': [XML_HEADERS[-1], 'Copyright', 'dict.c', 'list.c']}[name]
                paths = [case.source / path for path in required]
                paths += [build / path for path in DEV_GENERATED.get(name, [])]
                for path in paths:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'toybox')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                if name == 'libuv':
                    inet = case.source / 'src/inet.c'
                    original = inet.read_bytes()
                    inet.write_bytes(INET_NOTICE[:-4])
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    inet.write_bytes(original)
                if name == 'libxml2':
                    for stem in ('dict', 'list'):
                        path = case.source / (stem + '.c')
                        original = path.read_bytes()
                        path.write_text('/*\n * Copyright incomplete\n */\n')
                        self.assertNotEqual(case.run('stage-install').returncode, 0)
                        self.assertFalse(case.stage.exists())
                        path.write_bytes(original)
                if name != 'sqlite':
                    directory = {'pcre2': build / 'interface', 'libxml2': build / 'libxml',
                                 'libevent': build / 'include/event2', 'libuv': case.source / 'include/uv'}[name]
                    actual = directory.with_name(directory.name + '-actual')
                    directory.rename(actual)
                    directory.symlink_to(actual, target_is_directory=True)
                    self.assertNotEqual(case.run('stage-install').returncode, 0)
                    self.assertFalse(case.stage.exists())
                    directory.unlink()
                    actual.rename(directory)
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(len(case.events()), 2)

    def test_dev_library_failures(self):
        for name in DEV_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                dev_inputs(case)
                self.assertEqual(case.run('configure').returncode, 0)
                output = case.source if name == 'sqlite' else case.source.parent / 'build'
                partial = output / 'partial'
                run = case.run('build', changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                self.assertEqual(run.returncode, 37, run.stderr)
                self.assertEqual(partial.read_bytes(), b'partial')
                self.assertFalse(case.stage.exists())
                self.assertEqual(len(case.events()), 1 if name == 'sqlite' else 2)
                if name == 'sqlite':
                    self.assertFalse((case.source / 'sqlite3.o').exists())
                    run = case.run('build', changes={'FIXTURE_SQLITE_AR_EXIT': '38'})
                    self.assertEqual(run.returncode, 38, run.stderr)
                    self.assertEqual((case.source / 'sqlite3.o').read_bytes(), b'sqlite object')
                    self.assertFalse((case.source / 'libsqlite3.a').exists())
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 3)
                else:
                    self.assertFalse((output / 'out').exists())

    def http_commands(self, case):
        name = case.package
        build = str(case.source.parent / 'build')
        configure = ['-S', '.', '-B', build, '-G', 'Ninja',
                     '-DCMAKE_TOOLCHAIN_FILE=' + case.env['CMAKE_TOOLCHAIN_FILE'],
                     '-DCMAKE_ARCHIVE_OUTPUT_DIRECTORY=' + build + '/out',
                     '-DCMAKE_INSTALL_PREFIX=/usr']
        if name == 'brotli':
            configure += ['-DBUILD_SHARED_LIBS=OFF', '-DCMAKE_BUILD_TYPE=None',
                          '-DBROTLI_BUILD_FOR_PACKAGE=OFF', '-DBROTLI_BUILD_TOOLS=OFF',
                          '-DBROTLI_DISABLE_TESTS=ON']
            targets = ['brotlidec', 'brotlicommon']
        else:
            configure += ['-DCMAKE_INSTALL_LIBDIR=lib', '-DCMAKE_BUILD_TYPE=None',
                          '-DSTATIC_LIB_SUFFIX=', '-DENABLE_LIB_ONLY=ON']
            if name == 'nghttp2':
                configure += ['-DBUILD_SHARED_LIBS=OFF', '-DBUILD_STATIC_LIBS=ON']
                configure += ['-D' + flag + '=OFF' for flag in (
                    'ENABLE_APP ENABLE_HPACK_TOOLS ENABLE_EXAMPLES ENABLE_FAILMALLOC '
                    'ENABLE_THREADS ENABLE_HTTP3 ENABLE_DOC BUILD_TESTING WITH_LIBXML2 '
                    'WITH_JEMALLOC WITH_MRUBY WITH_NEVERBLEED WITH_LIBBPF WITH_WOLFSSL').split()]
                configure += ['-DCMAKE_DISABLE_FIND_PACKAGE_' + dependency + '=ON' for dependency in (
                    'Python3 OpenSSL Libngtcp2 Libnghttp3 Systemd Jansson Libevent LibXml2 '
                    'Jemalloc Threads').split()]
            else:
                configure += ['-DENABLE_SHARED_LIB=OFF', '-DENABLE_STATIC_LIB=ON',
                              '-DBUILD_TESTING=OFF', '-DENABLE_ASAN=OFF']
                if name == 'ngtcp2':
                    configure += ['-DENABLE_' + dependency + '=OFF' for dependency in
                                  ('JEMALLOC', 'GNUTLS', 'OPENSSL', 'BORINGSSL', 'PICOTLS', 'WOLFSSL')]
            targets = [name + '_static']
        return [configure, ['--build', build, '--parallel', '1', '--target', *targets]]

    def test_http_library_previews(self):
        self.check_tool_previews({name: {} for name in HTTP_LIBS}, HTTP_ARCHIVES)
        for flag in ('+tls', '+openssl', '+gnutls', '+boringssl', '+picotls',
                     '+wolfssl', '+jemalloc', '+shared', '+tests', '+examples'):
            self.command('base/ngtcp2', '--use=' + flag, code=64)

    def test_http_library_phases(self):
        for name in HTTP_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    http_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    manual = 'README.md' if name == 'brotli' else 'README.rst'
                    notice = 'LICENSE' if name == 'brotli' else 'COPYING'
                    if profile == 'lean':
                        (case.source / manual).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    payload = {'lib/' + library: name.encode() for library in HTTP_ARCHIVES[name]}
                    for header in HTTP_HEADERS[name]:
                        payload['include/' + '/'.join(header.split('/')[-2:])] = header.encode()
                    if name in HTTP_VERSION:
                        payload['include/' + HTTP_VERSION[name]] = b'target version'
                    payload[f'share/licenses/{name}/' + ('license.txt' if name == 'brotli' else 'copying.txt')] = notice.encode()
                    if name == 'nghttp2':
                        payload['share/licenses/nghttp2/sfparse-copying.txt'] = b'/*\n * Copyright (c) 2023 sfparse contributors\n */\n'
                    if name == 'nghttp3':
                        payload['share/licenses/nghttp3/sfparse-copying.txt'] = b'lib/sfparse/COPYING'
                    if profile == 'default':
                        payload[f'share/doc/{name}/{manual}'] = manual.encode()
                    self.assert_payload(case, payload)
                    self.assertEqual([event['argv'] for event in case.events()], self.http_commands(case))
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), 2)

    def test_http_library_rejections(self):
        for name in HTTP_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                http_inputs(case)
                for missing in ('CMAKE', 'CMAKE_TOOLCHAIN_FILE'):
                    self.assertNotEqual(case.run('configure', omit=(missing,)).returncode, 0)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                self.assertFalse(case.events())
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                build = case.source.parent / 'build'
                if name == 'ngtcp2':
                    generated = build / 'lib/includes/ngtcp2/version.h'
                    data = generated.read_bytes()
                    generated.unlink()
                    self.assertNotEqual(case.run('build').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                    self.assertFalse((build / 'out').exists())
                    generated.write_bytes(data)
                (build / 'out').symlink_to(case.source)
                self.assertNotEqual(case.run('build').returncode, 0)
                (build / 'out').unlink()
                self.assertEqual(len(case.events()), 1)
                self.assertEqual(case.run('build').returncode, 0)
                required = [case.source / HTTP_HEADERS[name][-1],
                            case.source / ('LICENSE' if name == 'brotli' else 'COPYING')]
                if name in HTTP_VERSION:
                    required.append(build / 'lib/includes' / HTTP_VERSION[name])
                if name == 'nghttp3':
                    required.append(case.source / 'lib/sfparse/COPYING')
                if name == 'nghttp2':
                    required.append(case.source / 'lib/sfparse.c')
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.symlink_to(case.source / 'toybox')
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.unlink()
                    path.write_bytes(data)
                header_dir = case.source / ('c/include/brotli' if name == 'brotli' else 'lib/includes/' + name)
                real_dir = header_dir.with_name(header_dir.name + '-real')
                header_dir.rename(real_dir)
                header_dir.symlink_to(real_dir, target_is_directory=True)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertFalse(case.stage.exists())
                header_dir.unlink()
                real_dir.rename(header_dir)
                case.stage.mkdir(parents=True)
                (case.stage / 'partial').write_bytes(b'preserve')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual((case.stage / 'partial').read_bytes(), b'preserve')
                self.assertEqual(len(case.events()), 2)

    def test_http_library_failures(self):
        for name in HTTP_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                http_inputs(case)
                build = case.source.parent / 'build'
                self.assertEqual(case.run('configure').returncode, 0)
                partial = build / 'partial'
                run = case.run('build', changes={'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
                self.assertEqual(run.returncode, 37, run.stderr)
                self.assertEqual(partial.read_bytes(), b'partial')
                self.assertFalse((build / 'out').exists())
                self.assertFalse(case.stage.exists())
                self.assertEqual(len(case.events()), 2)

    def test_data_library_previews(self):
        self.check_tool_previews({'expat': {}, 'jsoncpp': {}, 'libyaml': {}, 'utf8proc': {}},
                                 {'expat': ['libexpat.a', 'expat.h', 'expat_external.h', 'expat_config.h'],
                                  'jsoncpp': ['libjsoncpp.a', 'json/json.h'],
                                  'libyaml': ['libyaml.a', 'yaml.h'],
                                  'utf8proc': ['libutf8proc.a', 'utf8proc.h']})

    def test_archive_previews(self):
        self.check_tool_previews({'tar': {}, 'libarchive': {'zlib': 'no'}, 'libzip': {}},
                                 {'libarchive': ['libarchive.a', 'archive.h', 'archive_entry.h'],
                                  'libzip': ['libzip.a', 'zip.h', 'zipconf.h', 'zlib-required']})
        self.command('base/libzip', '--use=-zlib', code=64)

    def archive_commands(self, case, env):
        if case.package == 'tar':
            return [['./configure', '--prefix=/usr', '--build=build-fixture',
                     '--host=target-fixture', '--disable-dependency-tracking',
                     '--enable-cross-guesses=conservative', '--disable-nls', '--disable-acl',
                     '--without-posix-acls', '--without-selinux', '--without-xattrs'],
                    ['-j1', '-C', 'gnu'], ['-j1', '-C', 'lib'], ['-j1', '-C', 'src']]
        build = str(case.source.parent / 'build')
        configure = ['-S', '.', '-B', build, '-G', 'Ninja',
                     '-DCMAKE_TOOLCHAIN_FILE=' + case.env['CMAKE_TOOLCHAIN_FILE'],
                     '-DCMAKE_ARCHIVE_OUTPUT_DIRECTORY=' + build + '/out',
                     '-DCMAKE_INSTALL_PREFIX=/usr', '-DBUILD_SHARED_LIBS=OFF']
        if case.package in DATA_LIBS or case.package == 'oniguruma':
            target, flags = {
                'oniguruma': ('onig', 'BUILD_TEST=OFF ENABLE_POSIX_API=OFF ENABLE_BINARY_COMPATIBLE_POSIX_API=OFF '
                              'INSTALL_DOCUMENTATION=OFF INSTALL_EXAMPLES=OFF'),
                'expat': ('expat', 'EXPAT_SHARED_LIBS=OFF EXPAT_BUILD_TOOLS=OFF EXPAT_BUILD_EXAMPLES=OFF '
                          'EXPAT_BUILD_TESTS=OFF EXPAT_BUILD_DOCS=OFF EXPAT_BUILD_FUZZERS=OFF '
                          'EXPAT_BUILD_PKGCONFIG=OFF EXPAT_OSSFUZZ_BUILD=OFF EXPAT_ENABLE_INSTALL=OFF'),
                'libyaml': ('yaml', 'BUILD_TESTING=OFF YAML_STATIC_LIB_NAME=yaml'),
                'utf8proc': ('utf8proc', 'UTF8PROC_INSTALL=OFF UTF8PROC_ENABLE_TESTING=OFF'),
                'jsoncpp': ('jsoncpp_static', 'BUILD_STATIC_LIBS=ON BUILD_OBJECT_LIBS=OFF STATIC_SUFFIX:STRING= '
                            'JSONCPP_WITH_TESTS=OFF JSONCPP_WITH_POST_BUILD_UNITTEST=OFF JSONCPP_WITH_EXAMPLE=OFF '
                            'JSONCPP_WITH_INSTALL=OFF JSONCPP_WITH_PKGCONFIG_SUPPORT=OFF JSONCPP_WITH_CMAKE_PACKAGE=OFF'),
            }[case.package]
            configure += ['-D' + flag for flag in flags.split()]
        elif case.package == 'libarchive':
            target = 'archive_static'
            disabled = ('INSTALL TEST TAR CPIO CAT UNZIP MBEDTLS NETTLE OPENSSL MD LIBB2 '
                        'LZ4 LZO LZMA ZSTD BZip2 LIBXML2 BSDXML EXPAT PCREPOSIX PCRE2POSIX '
                        'LIBGCC XATTR ACL ICONV')
            configure += ['-DENABLE_' + key + '=OFF' for key in disabled.split()]
            configure.append('-DENABLE_ZLIB=' + ('ON' if env['ORIGINS_ZLIB'] == 'yes' else 'OFF'))
        else:
            target = 'zip'
            disabled = ('LIBZIP_DO_INSTALL BUILD_TOOLS BUILD_DOC BUILD_REGRESS BUILD_OSSFUZZ '
                        'BUILD_EXAMPLES ENABLE_COMMONCRYPTO ENABLE_GNUTLS ENABLE_OPENSSL '
                        'ENABLE_WINDOWS_CRYPTO ENABLE_BZIP2 ENABLE_LZMA ENABLE_ZSTD')
            configure += ['-D' + key + '=OFF' for key in disabled.split()]
        return [configure, ['--build', build, '--parallel', '1', '--target', target]]

    def test_data_library_phases(self):
        for name in DATA_LIBS:
            for profile in ('default', 'lean'):
                with self.subTest(name=name, profile=profile), fixture(name) as case:
                    archive_inputs(case)
                    env = self.plan('base/' + name, '--profile', profile)['selection']['environment']
                    readme = 'ReadMe.md' if name == 'libyaml' else 'README.md'
                    if profile == 'lean':
                        (case.source / readme).unlink()
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    notice = 'copying' if name == 'expat' else 'license'
                    payload = {'lib/' + case.env['FIXTURE_ARCHIVE']: name.encode(),
                               f'share/licenses/{name}/{notice}.txt': DATA_NOTICES[name].encode()}
                    for header in DATA_HEADERS[name]:
                        path = header if name == 'jsoncpp' else 'include/' + header.split('/')[-1]
                        payload[path] = header.encode()
                    if name == 'expat':
                        payload['include/expat_config.h'] = b'target config'
                    if profile == 'default':
                        payload[f'share/doc/{name}/README.md'] = readme.encode()
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual([e['argv'] for e in case.events()], self.archive_commands(case, env))

    def test_data_library_rejections(self):
        for name in DATA_LIBS:
            with self.subTest(name=name), fixture(name) as case:
                archive_inputs(case)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                self.assertNotEqual(case.run('configure', omit=('CMAKE_TOOLCHAIN_FILE',)).returncode, 0)
                self.assertFalse(case.events())
                self.assertEqual(case.run('configure').returncode, 0)
                self.assertNotEqual(case.run('configure').returncode, 0)
                build = case.source.parent / 'build'
                (build / 'out').symlink_to(case.source)
                self.assertNotEqual(case.run('build').returncode, 0)
                (build / 'out').unlink()
                self.assertEqual(case.run('build').returncode, 0)
                required = [case.source / item for item in (DATA_NOTICES[name], DATA_HEADERS[name][-1])]
                if name == 'expat':
                    required.append(build / 'expat_config.h')
                for path in required:
                    data = path.read_bytes()
                    path.unlink()
                    self.assertNotEqual(case.run('stage-install', changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
                    self.assertFalse(case.stage.exists())
                    path.write_bytes(data)
                case.stage.mkdir(parents=True)
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                self.assertEqual(list(case.stage.iterdir()), [])
                self.assertEqual(len(case.events()), 2)

    def test_archive_phases(self):
        for name in ARCHIVES:
            profiles = [(), ('--profile', 'lean')]
            if name == 'libarchive':
                profiles += [('--use=+zlib',), ('--use=+zlib,-docs',)]
            for args in profiles:
                with self.subTest(name=name, args=args), fixture(name) as case:
                    archive_inputs(case)
                    env = self.plan('base/' + name, *args)['selection']['environment']
                    for phase in ('patch', 'configure', 'build', 'stage-install'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertEqual([e['argv'] for e in case.events()], self.archive_commands(case, env))
                    notice = 'LICENSE' if name == 'libzip' else 'COPYING'
                    payload = {f'share/licenses/{name}/{notice.lower()}.txt': (case.source / notice).read_bytes()}
                    if name == 'tar':
                        payload['bin/tar'] = b'src/tar'
                    else:
                        payload['lib/' + name + '.a'] = name.encode()
                        if name == 'libarchive':
                            payload['include/archive.h'] = b'libarchive/archive.h'
                            payload['include/archive_entry.h'] = b'libarchive/archive_entry.h'
                        else:
                            payload['include/zip.h'] = b'lib/zip.h'
                            payload['include/zipconf.h'] = b'#define ZIP_STATIC'
                    if env['ORIGINS_DOCS'] == 'yes':
                        section = '1' if name == 'tar' else '3'
                        manual = {'tar': b'doc/tar.1', 'libarchive': b'libarchive/libarchive.3',
                                  'libzip': b'man/libzip.man'}[name]
                        payload[f'share/man/man{section}/{name}.{section}'] = manual
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                    self.assertNotEqual(case.run('build', changes=env).returncode, 0)
                    self.assertEqual(len(case.events()), len(self.archive_commands(case, env)))

    def test_archive_rejections(self):
        with fixture('libarchive') as case:
            archive_inputs(case)
            self.assertEqual(case.run('configure', changes={'ORIGINS_ZLIB': 'auto'}).returncode, 64)
            self.assertEqual(case.events(), [])
            env = {'ORIGINS_ZLIB': 'yes', 'FIXTURE_NO_ZLIB': '1'}
            self.assertEqual(case.run('configure', changes=env).returncode, 64)
            self.assertEqual(case.run('build', changes=env).returncode, 64)
            self.assertEqual(len(case.events()), 1)
        for name in ARCHIVES:
            with self.subTest(name=name), fixture(name) as case:
                archive_inputs(case)
                self.assertEqual(case.run('configure', changes={'ORIGINS_DOCS': 'auto'}).returncode, 64)
                if name != 'tar':
                    self.assertNotEqual(case.run('configure', omit=('CMAKE_TOOLCHAIN_FILE',)).returncode, 0)
                    self.assertEqual(case.events(), [])
                self.assertEqual(case.run('configure').returncode, 0)
                if name != 'tar':
                    self.assertNotEqual(case.run('configure').returncode, 0)
                    self.assertEqual(len(case.events()), 1)
                self.assertEqual(case.run('build').returncode, 0)
                lean = {'ORIGINS_DOCS': 'no'}
                notice = case.source / ('LICENSE' if name == 'libzip' else 'COPYING')
                data = notice.read_bytes()
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                notice.write_bytes(data)
                path = case.source / {'tar': 'src/tar', 'libarchive': 'libarchive/archive_entry.h',
                                      'libzip': '../build/zipconf.h'}[name]
                path.unlink()
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                path.symlink_to(notice)
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                self.assertFalse(case.stage.exists())

    def test_text_tool_previews(self):
        self.check_tool_previews({'grep': {}, 'findutils': {}, 'tree': {},
                                  'less': {'secure': 'no'}, 'gawk': {'lint': 'yes'}},
                                 {'findutils': ['find', 'xargs']})

    def test_source_tool_previews(self):
        defaults = {'patch': {'merge': 'yes'}, 'diffutils': {},
                    'sed': {'i18n': 'yes'}, 'm4': {'changeword': 'no'}}
        self.check_tool_previews(defaults, SOURCE_COMMANDS)

    def check_tool_previews(self, defaults, commands):
        for name, flags in defaults.items():
            pkg = 'base/' + name
            default = self.plan(pkg)
            self.assertEqual(default['selection']['options'], {'docs': 'yes', **flags})
            self.assertEqual(default['selection']['fixed'], commands.get(name, [name]))
            lean = self.plan(pkg, '--profile', 'lean')
            self.assertEqual(lean['selection']['options'], {'docs': 'no', **flags})
            for bad in ('+threads', '-licenses', '+docs,-docs'):
                self.command(pkg, '--use=' + bad, code=64)
            identities = set()
            for values in itertools.product(('no', 'yes'), repeat=len(flags) + 1):
                options = dict(zip(['docs', *flags], values))
                use = ','.join(('+' if v == 'yes' else '-') + k for k, v in options.items())
                plan = self.plan(pkg, '--use=' + use)
                self.assertEqual(plan['modification'], 'vanilla')
                self.assertEqual(plan['base_sha256'], default['base_sha256'])
                self.assertEqual(plan['selection']['environment'],
                                 {'ORIGINS_' + k.upper(): v for k, v in options.items()})
                self.assertNotIn(plan['selection_sha256'], identities)
                identities.add(plan['selection_sha256'])

    def text_commands(self, name, env):
        if name == 'tree':
            return [['-std=c11', '-DLARGEFILE_SOURCE', '-D_FILE_OFFSET_BITS=64',
                     *TREE_UNITS, '-o', 'tree']]
        configure = ['./configure', '--prefix=/usr', '--build=build-fixture',
                     '--host=target-fixture']
        if name == 'less':
            configure += ['--with-regex=posix', '--with-secure=' + env['ORIGINS_SECURE']]
            return [configure, ['-j1', 'less']]
        configure.append('--disable-dependency-tracking')
        if name == 'gawk':
            configure += ['--disable-nls', '--disable-extensions', '--disable-mpfr',
                          '--disable-pma', '--without-readline', '--enable-lint=' + env['ORIGINS_LINT']]
            return [configure, ['-j1', '-C', 'support'], ['-j1', 'gawk']]
        configure += ['--enable-cross-guesses=conservative', '--disable-nls']
        if name == 'findutils':
            configure.append('--without-selinux')
            return [configure] + [['-j1', '-C', d] for d in ('gl/lib', 'lib', 'find', 'xargs')]
        configure.append('--disable-perl-regexp')
        commands = [configure, ['-j1', '-C', 'lib'], ['-j1', '-C', 'src']]
        if env['ORIGINS_DOCS'] == 'yes':
            commands.append(['-j1', '-C', 'doc', 'grep.1'])
        return commands

    def test_text_tool_phases(self):
        manuals = {'grep': ['doc/grep.1'], 'findutils': ['find/find.1', 'xargs/xargs.1'],
                   'gawk': ['doc/gawk.1'], 'tree': ['doc/tree.1'], 'less': ['less.nro']}
        extras = {'less': '+secure', 'gawk': '-lint'}
        for name in TEXT_TOOLS:
            profiles = [(), ('--profile', 'lean')]
            if name in extras:
                profiles.append(('--use=' + extras[name],))
            for args in profiles:
                with self.subTest(name=name, args=args), fixture(name) as case:
                    outputs = text_tool_inputs(case)
                    env = self.plan('base/' + name, *args)['selection']['environment']
                    for phase in ('patch', 'configure', 'build'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertEqual([e['argv'] for e in case.events()], self.text_commands(name, env))
                    payload = {}
                    for output, manual in zip(outputs, manuals[name], strict=True):
                        cmd = (case.source / output).name
                        payload['bin/' + cmd] = output.encode()
                        if env['ORIGINS_DOCS'] == 'yes':
                            if name != 'grep':
                                path = case.source / manual
                                path.parent.mkdir(exist_ok=True)
                                path.write_bytes(manual.encode())
                            payload[f'share/man/man1/{cmd}.1'] = manual.encode()
                    notices = {'tree': ['LICENSE'], 'less': ['COPYING', 'LICENSE'],
                               'gawk': ['COPYING', 'missing_d/COPYING.LIB']}.get(name, ['COPYING'])
                    for notice in notices:
                        path = case.source / notice
                        payload[f'share/licenses/{name}/{path.name.lower()}.txt'] = path.read_bytes()
                    run = case.run('stage-install', changes=env)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_text_tool_rejections(self):
        for name in TEXT_TOOLS:
            with self.subTest(name=name), fixture(name) as case:
                outputs = text_tool_inputs(case)
                for key in self.plan('base/' + name)['selection']['environment']:
                    self.assertEqual(case.run('build', changes={key: 'auto'}).returncode, 64)
                if name == 'grep':
                    manual = case.source / 'doc/grep.1'
                    manual.write_bytes(b'stale')
                    self.assertNotEqual(case.run('build').returncode, 0)
                    manual.unlink()
                last = case.source / outputs[-1]
                last.symlink_to('absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(case.events(), [])
                last.unlink()
                for output in outputs:
                    (case.source / output).write_bytes(b'command')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                notice = case.source / {'tree': 'LICENSE', 'less': 'LICENSE',
                                        'gawk': 'missing_d/COPYING.LIB'}.get(name, 'COPYING')
                notice.unlink()
                lean = {'ORIGINS_DOCS': 'no'}
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                notice.symlink_to(last)
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                self.assertFalse(case.stage.exists())

    def test_source_tool_phases(self):
        flags = {'patch': '-merge', 'diffutils': '', 'sed': '-i18n', 'm4': '+changeword'}
        for name, override in flags.items():
            profiles = [(), ('--profile', 'lean')]
            if override:
                profiles.append(('--use=' + override,))
            for args in profiles:
                with self.subTest(name=name, args=args), fixture(name) as case:
                    outputs = source_tool_inputs(case)
                    env = self.plan('base/' + name, *args)['selection']['environment']
                    for phase in ('patch', 'configure', 'build'):
                        result = case.run(phase, changes=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                    configure = ['./configure', '--prefix=/usr', '--build=build-fixture',
                                 '--host=target-fixture', '--disable-dependency-tracking',
                                 '--enable-cross-guesses=conservative']
                    if name != 'patch':
                        configure.append('--disable-nls')
                    if override:
                        flag = override[1:]
                        configure.append('--enable-' + flag + '=' + env['ORIGINS_' + flag.upper()])
                    builds = [['-j1', '-C', 'lib'], ['-j1', '-C', 'src']]
                    if name == 'sed':
                        builds = [['-j1', 'sed/sed']]
                    self.assertEqual([e['argv'] for e in case.events()], [configure, *builds])
                    payload = {f'share/licenses/{name}/copying.txt': (case.source / 'COPYING').read_bytes()}
                    for output in outputs:
                        cmd = (case.source / output).name
                        payload['bin/' + cmd] = output.encode()
                        if env['ORIGINS_DOCS'] == 'yes':
                            folder = 'man' if name == 'diffutils' else 'doc'
                            manual = case.source / ('patch.man' if name == 'patch'
                                                    else f'{folder}/{cmd}.1')
                            manual.parent.mkdir(exist_ok=True)
                            manual.write_bytes(cmd.encode())
                            payload[f'share/man/man1/{cmd}.1'] = cmd.encode()
                    result = case.run('stage-install', changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def test_source_tool_rejections(self):
        for name in SOURCE_TOOLS:
            with self.subTest(name=name), fixture(name) as case:
                outputs = source_tool_inputs(case)
                for key in self.plan('base/' + name)['selection']['environment']:
                    self.assertEqual(case.run('configure', changes={key: 'auto'}).returncode, 64)
                last = case.source / outputs[-1]
                last.symlink_to('absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(case.events(), [])
                last.unlink()
                for path in outputs:
                    (case.source / path).write_bytes(b'command')
                self.assertNotEqual(case.run('stage-install').returncode, 0)
                lean = {'ORIGINS_DOCS': 'no'}
                notice = case.source / 'COPYING'
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                notice.symlink_to(last)
                self.assertNotEqual(case.run('stage-install', changes=lean).returncode, 0)
                self.assertFalse(case.stage.exists())

    def test_compression_previews(self):
        features = {'bzip2': ['recover'], 'gzip': [], 'xz': ['small', 'threads'],
                    'zstd': ['threads']}
        for name, flags in features.items():
            pkg = 'base/' + name
            default = self.plan(pkg)
            self.assertEqual(default['selection']['options'], dict.fromkeys(flags, 'no') | {'docs': 'yes'})
            self.assertEqual(default['selection_sha256'],
                             self.plan(pkg, '--profile', 'lean', '--use=+docs')['selection_sha256'])
            identities = set()
            for values in itertools.product(('no', 'yes'), repeat=len(flags) + 1):
                options = dict(zip(['docs'] + flags, values))
                use = ','.join(('+' if v == 'yes' else '-') + k for k, v in options.items())
                plan = self.plan(pkg, '--use=' + use)
                self.assertEqual(plan['modification'], 'vanilla')
                self.assertEqual(plan['base_sha256'], default['base_sha256'])
                self.assertEqual(plan['selection']['environment'],
                                 {'ORIGINS_' + k.upper(): v for k, v in options.items()})
                self.assertNotIn(plan['selection_sha256'], identities)
                identities.add(plan['selection_sha256'])
            for invalid in ('+dispatch', '-licenses', '+docs,-docs'):
                self.command(pkg, '--use=' + invalid, code=64)

    def test_compression_phases(self):
        features = {'bzip2': '+recover', 'gzip': '', 'xz': '+threads,+small', 'zstd': '+threads'}
        notices = {'bzip2': ['LICENSE'], 'gzip': ['COPYING'], 'zstd': ['LICENSE', 'COPYING'],
                   'xz': ['COPYING', 'COPYING.0BSD', 'COPYING.GPLv2', 'COPYING.GPLv3', 'COPYING.LGPLv2.1']}
        for name in COMPRESSION:
            profiles = [(), ('--profile', 'lean')]
            if features[name]:
                profiles.append(('--use=-docs,' + features[name],))
            if name == 'xz':
                profiles.extend([('--use=+small',), ('--use=+threads',)])
            for args in profiles:
                with self.subTest(name=name, args=args), fixture(name) as case:
                    compression_inputs(case)
                    env = self.plan('base/' + name, *args)['selection']['environment']
                    for phase in ('patch', 'configure', 'build'):
                        run = case.run(phase, changes=env)
                        self.assertEqual(run.returncode, 0, run.stderr)
                    commands = [event['argv'] for event in case.events()]
                    self.assert_compression_commands(name, env, commands)
                    payload = {'bin/' + name: b'all' if name == 'xz' else name.encode()}
                    if env.get('ORIGINS_RECOVER') == 'yes':
                        payload['bin/bzip2recover'] = b'bzip2recover'
                    for notice in notices[name]:
                        (case.source / notice).write_bytes(notice.encode())
                        payload[f'share/licenses/{name}/{notice.lower()}.txt'] = notice.encode()
                    if env['ORIGINS_DOCS'] == 'yes':
                        folder = {'xz': 'src/xz', 'zstd': 'programs'}.get(name, '.')
                        (case.source / folder / (name + '.1')).write_bytes(b'manual')
                        payload['share/man/man1/' + name + '.1'] = b'manual'
                    result = case.run('stage-install', changes=env)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assert_payload(case, payload)
                    self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)

    def assert_compression_commands(self, name, env, commands):
        threads = env.get('ORIGINS_THREADS') == 'yes'
        if name == 'bzip2':
            expected = [['-D_FILE_OFFSET_BITS=64', *BZIP2_UNITS, '-o', 'bzip2']]
            if env['ORIGINS_RECOVER'] == 'yes':
                expected.append(['-D_FILE_OFFSET_BITS=64', 'bzip2recover.c', '-o', 'bzip2recover'])
            self.assertEqual(commands, expected)
        elif name == 'zstd':
            flags = ['-Ilib', '-Ilib/common', '-DXXH_NAMESPACE=ZSTD_', '-DDEBUGLEVEL=0',
                     '-DZSTD_DISABLE_ASM', '-DZSTD_LEGACY_SUPPORT=0', '-DBACKTRACE_ENABLE=0']
            if threads:
                flags += ['-DZSTD_MULTITHREAD', '-pthread']
            self.assertEqual(commands, [[*flags, *ZSTD_UNITS, '-o', 'zstd']])
        else:
            configure = ['./configure', '--prefix=/usr', '--build=build-fixture',
                         '--host=target-fixture', '--disable-dependency-tracking']
            if name == 'gzip':
                configure += ['--enable-cross-guesses=conservative', '--disable-dfltcc']
                builds = [['-j1', '-C', 'lib'], ['-j1', 'version.h', 'version.c'], ['-j1', 'gzip']]
            else:
                configure += ['--disable-shared', '--enable-static', '--disable-nls', '--disable-scripts',
                              '--disable-xzdec', '--disable-lzmadec', '--disable-lzmainfo',
                              '--disable-lzma-links', '--disable-doc',
                              '--enable-threads=' + ('posix' if threads else 'no'),
                              '--enable-small=' + env['ORIGINS_SMALL']]
                builds = [['-j1', 'all']]
            self.assertEqual(commands, [configure, *builds])

    def test_compression_rejections(self):
        for name in COMPRESSION:
            with self.subTest(name=name), fixture(name) as case:
                compression_inputs(case)
                env = self.plan('base/' + name, '--profile', 'lean')['selection']['environment']
                for option in env:
                    self.assertEqual(case.run('build', changes={option: 'auto'}).returncode, 64)
                binding = 'MAKE' if name in ('gzip', 'xz') else 'CC'
                self.assertNotEqual(case.run('build', omit=(binding,)).returncode, 0)
                output = case.source / ('src/xz/xz' if name == 'xz' else name)
                output.symlink_to('absent')
                self.assertNotEqual(case.run('build').returncode, 0)
                self.assertEqual(case.events(), [])
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                output.unlink()
                output.write_bytes(b'command')
                if name == 'xz':
                    for suffix in ('0BSD', 'GPLv2', 'GPLv3', 'LGPLv2.1'):
                        (case.source / ('COPYING.' + suffix)).write_bytes(b'notice')
                self.assertNotEqual(case.run('stage-install').returncode, 0)  # no manual
                notice = case.source / ('LICENSE' if name == 'bzip2' else 'COPYING')
                notice.unlink()
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                notice.symlink_to(output)
                self.assertNotEqual(case.run('stage-install', changes=env).returncode, 0)
                self.assertFalse(case.stage.exists())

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

    def copy_make_preview(self, case):
        tools = case.root / 'tools'
        tools.mkdir()
        for f in (TOOL, TOOL.with_name('source_store.py')):
            shutil.copyfile(f, tools / f.name)
        pkg = case.root / 'packages/base/make/4.4.1'
        shutil.copytree(case.recipe, pkg)
        catalog = case.root / 'packages/choices.json'
        shutil.copyfile(ROOT / 'packages/choices.json', catalog)
        return tools / TOOL.name, pkg, catalog

    def test_catalog_capacity(self):
        with fixture('make') as case:
            tool, _, catalog = self.copy_make_preview(case)
            original = catalog.read_bytes()
            script = tool.read_text()
            pin = digest(original)
            self.assertIn(pin, script)

            def repin(data):
                catalog.write_bytes(data)
                tool.write_text(script.replace(pin, digest(data)))

            # JSON whitespace grows the catalog without changing any selection.
            limit = 131072
            row = json.loads(original)['base/make']
            exact = json.dumps({'base/make': row}).encode().ljust(limit)
            self.assertEqual(len(exact), limit)
            repin(exact)
            self.assertEqual(self.command('base/make', tool=tool), self.command('base/make'))

            catalog.write_bytes(exact[:-1] + b'\n')
            self.command('base/make', code=2, tool=tool)
            repin(exact + b' ')
            self.command('base/make', code=2, tool=tool)
            repin(b'{"base/make":{},' + exact.rstrip()[1:])
            self.command('base/make', code=2, tool=tool)
            repin(exact)
            target = catalog.with_suffix('.real')
            catalog.rename(target)
            catalog.symlink_to(target)
            self.command('base/make', code=2, tool=tool)

    def test_changed_recipe_is_never_run(self):
        with fixture('make') as case:
            tool, pkg, catalog = self.copy_make_preview(case)
            self.command('base/make', tool=tool)
            canary = case.root / 'ran'
            for name in ('files/grep-status.patch', 'package.mk.in', 'source.kv', 'phases.sh.in'):
                path = pkg / name
                initial = path.read_bytes()
                path.write_text(f'$(shell touch "{canary}")\n')
                self.command('base/make', '--use=+grep-status', code=2, tool=tool)
                self.assertFalse(canary.exists())
                path.write_bytes(initial)
            catalog.write_bytes(catalog.read_bytes().replace(b'"grep-status": "no"', b'"grep-status": "yes"'))
            self.command('base/make', code=2, tool=tool)


if __name__ == '__main__':
    unittest.main(verbosity=2)
