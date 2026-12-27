# SPDX-License-Identifier: BSD-2-Clause
"""Offline desktop record and byte-comparison controls. Never execute recipes."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('desktop_inputs', ROOT / 'tools/desktop_inputs.py')
desktop = importlib.util.module_from_spec(spec)
spec.loader.exec_module(desktop)


class DesktopInputs(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.addCleanup(self.work.cleanup)
        self.root = Path(self.work.name).resolve()
        self.inventory = self.root / 'packages/inputs/aether-desktop.json'
        self.inventory.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / 'packages/inputs/aether-desktop.json', self.inventory)
        self.data = json.loads(self.inventory.read_text())
        for item in self.data['inputs']:
            path = self.root / item['record']
            path.parent.mkdir(parents=True)
            shutil.copyfile(ROOT / item['record'], path)

    def write(self, data):
        self.inventory.write_text(json.dumps(data))

    def test_record_agreement(self):
        result = desktop.validate(self.root)
        self.assertEqual(result['source_records'], 15)
        self.assertEqual(result['archives'], 'not-checked')
        self.assertEqual(result['desktop'], 'not-checked')
        self.assertEqual(result['authenticity'], 'deferred')
        self.assertEqual(result['installation'], 'not-run')

    def test_record_mismatch_and_missing(self):
        item = self.data['inputs'][0]
        path = self.root / item['record']
        path.write_text(path.read_text().replace('verification_result=defer',
                                                'verification_result=pass'))
        with self.assertRaisesRegex(ValueError, 'authenticity'):
            desktop.validate(self.root)
        path.unlink()
        with self.assertRaisesRegex(ValueError, 'missing regular input'):
            desktop.validate(self.root)

    def test_membership_and_duplicates(self):
        changed = copy.deepcopy(self.data)
        changed['inputs'].pop()
        self.write(changed)
        with self.assertRaisesRegex(ValueError, 'membership'):
            desktop.validate(self.root)
        changed = copy.deepcopy(self.data)
        changed['inputs'].append(changed['inputs'][0])
        self.write(changed)
        with self.assertRaisesRegex(ValueError, 'duplicate input'):
            desktop.validate(self.root)

    def test_metadata_rejections(self):
        for key, value in [('sha256', 'A' * 64), ('bytes', True),
                           ('bytes', 0), ('uri', 'file:///tmp/archive'),
                           ('archive', '../outside'), ('record', '/tmp/source.kv')]:
            with self.subTest(key=key, value=value):
                changed = copy.deepcopy(self.data)
                changed['inputs'][0][key] = value
                self.write(changed)
                with self.assertRaises(ValueError):
                    desktop.validate(self.root)

    def test_inventory_record_bytes_differ(self):
        changed = copy.deepcopy(self.data)
        changed['inputs'][0]['bytes'] += 1
        self.write(changed)
        with self.assertRaisesRegex(ValueError, 'differs from inventory'):
            desktop.validate(self.root)

    def test_desktop_paths_and_hashes(self):
        for name, sha in [('../outside', '0' * 64), ('module.c', 'invalid')]:
            with self.subTest(name=name):
                changed = copy.deepcopy(self.data)
                changed['desktop']['files'] = {name: sha}
                self.write(changed)
                with self.assertRaises(ValueError):
                    desktop.validate(self.root)

    def test_missing_changed_size_digest_and_symlink(self):
        name = 'archive.tar.xz'
        pin = hashlib.sha256(b'good').hexdigest()
        with self.assertRaisesRegex(ValueError, 'missing'):
            desktop.checksum(self.root, name, pin, 4)
        path = self.root / name
        path.write_bytes(b'bad')
        with self.assertRaisesRegex(ValueError, 'size mismatch'):
            desktop.checksum(self.root, name, pin, 4)
        path.write_bytes(b'evil')
        with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
            desktop.checksum(self.root, name, pin, 4)
        path.write_bytes(b'good')
        desktop.checksum(self.root, name, pin, 4)
        link = self.root / 'link'
        link.symlink_to(path)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            desktop.checksum(self.root, 'link', pin, 4)

    def live(self, change=None):
        data = json.loads((ROOT / 'packages/inputs/aether-desktop-live.json').read_text())
        if change:
            change(data)
        name = 'packages/inputs/aether-desktop-live.json'
        (self.root / name).write_text(json.dumps(data))
        return name

    def test_live_keeps_base_and_counts_overlay_notices(self):
        result = desktop.validate(self.root, manifest=self.live())
        self.assertEqual(result['source_records'], 15)
        self.assertEqual(result['desktop_files'], 29)
        self.assertEqual(result['overlay_notices'], 66)
        self.assertEqual(result['client_overlay'], 'not-checked')
        self.assertEqual(desktop.validate(self.root)['desktop_files'], 16)

    def test_live_missing_notice_rejects(self):
        def omit(data):
            package = next(p for p in data['packages'] if p['name'] == 'aether-desktop')
            package['files'] = [f for f in package['files'] if not f['input'].startswith('desktop-overlay/sysroot/')]
        with self.assertRaisesRegex(ValueError, 'overlay notice'):
            desktop.validate(self.root, manifest=self.live(omit))

    def test_live_changed_dependency_rejects(self):
        def change(data):
            data['packages'][0]['version'] = 'changed'
        with self.assertRaisesRegex(ValueError, 'dependency package changed'):
            desktop.validate(self.root, manifest=self.live(change))

    def test_live_changed_receipt_rejects(self):
        overlay = self.root / 'overlay'
        overlay.mkdir()
        (overlay / 'receipt.json').write_text('{}')
        with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
            desktop.validate(self.root, manifest=self.live(), client_overlay=overlay)

    def test_live_source_selection_rejects(self):
        def change(data):
            data['host_compiler']['bytes'] += 1
        with self.assertRaisesRegex(ValueError, 'compiler selection changed'):
            desktop.validate(self.root, manifest=self.live(change))


    def test_display_selection(self):
        base = 'packages/inputs/aether-desktop-modules.json'
        name = 'packages/inputs/aether-desktop-display.json'
        for file in (base, name):
            shutil.copyfile(ROOT / file, self.root / file)
        self.assertEqual(desktop.validate(self.root, manifest=name)['display'], 'separate-service')
        for change in ('server', 'owner', 'version', 'service', 'dependency', 'mode', 'notice', 'omission'):
            with self.subTest(change=change):
                data = json.loads((ROOT / name).read_bytes())
                packages = {p['name']: p for p in data['packages']}
                display = packages['aether-display']
                if change == 'server':
                    packages['xvfb-aether']['files'][0]['input'] = 'server/Xvfb-session.elf'
                elif change == 'owner':
                    packages['aether-desktop-owner']['files'][0]['input'] = 'command/session-owner.raw'
                elif change == 'version':
                    packages['aether-desktop-owner']['version'] = '3'
                elif change == 'service':
                    display['files'][0]['input'] = 'display/session.elf'
                elif change == 'dependency':
                    packages['xvfb-aether']['depends'].remove('aether-display')
                elif change == 'mode':
                    display['files'][0]['mode'] = '0644'
                elif change == 'notice':
                    display['files'].pop()
                else:
                    data['packages'].remove(display)
                (self.root / name).write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, 'display selection'):
                    desktop.validate(self.root, manifest=name)

    def test_vt_selection_requires_terminal_six_and_original_menu(self):
        name = 'packages/inputs/aether-desktop-vt.json'
        for variant in ('vt', 'menu', 'dual', 'pty', 'zsh', 'display', 'modules'):
            path = f'packages/inputs/aether-desktop-{variant}.json'
            shutil.copyfile(ROOT / path, self.root / path)
        self.assertEqual(desktop.validate(self.root, manifest=name)['console'], 'filesystem-zsh-vt')
        old = json.loads((ROOT / name).read_bytes())
        next(p for p in old['packages'] if p['name'] == 'aether-terminal')['version'] = '5'
        (self.root / name).write_text(json.dumps(old))
        with self.assertRaisesRegex(ValueError, 'VT selection'):
            desktop.validate(self.root, manifest=name)
        for role in ('aether-terminal', 'aether-desktop'):
            data = json.loads((ROOT / name).read_bytes())
            package = next(p for p in data['packages'] if p['name'] == role)
            package['files'][0]['input'] = 'client/menu-terminal.elf'
            (self.root / name).write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'VT selection'):
                desktop.validate(self.root, manifest=name)

    def test_menu_refuses_dual_components(self):
        name = 'packages/inputs/aether-desktop-menu.json'
        for variant in ('menu', 'dual', 'pty', 'zsh', 'display', 'modules'):
            path = f'packages/inputs/aether-desktop-{variant}.json'
            shutil.copyfile(ROOT / path, self.root / path)
        self.assertEqual(desktop.validate(self.root, manifest=name)['console'], 'filesystem-zsh-menu')
        dual = json.loads((ROOT / 'packages/inputs/aether-desktop-dual.json').read_bytes())
        for role in ('aether-desktop', 'aether-terminal', 'aether-desktop-owner'):
            data = json.loads((ROOT / name).read_bytes())
            for i, package in enumerate(data['packages']):
                if package['name'] == role:
                    data['packages'][i] = dual['packages'][i]
            (self.root / name).write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'menu selection'):
                desktop.validate(self.root, manifest=name)

    def test_dual_selection_rejects_single_window_roles(self):
        name = 'packages/inputs/aether-desktop-dual.json'
        for variant in ('dual', 'pty', 'zsh', 'display', 'modules'):
            path = f'packages/inputs/aether-desktop-{variant}.json'
            shutil.copyfile(ROOT / path, self.root / path)
        self.assertEqual(desktop.validate(self.root, manifest=name)['console'], 'filesystem-zsh-dual')
        for role in ('aether-terminal', 'go-command-client', 'aether-desktop-owner'):
            data = json.loads((ROOT / name).read_bytes())
            single = json.loads((ROOT / 'packages/inputs/aether-desktop-pty.json').read_bytes())
            for i, package in enumerate(data['packages']):
                if package['name'] == role:
                    data['packages'][i] = single['packages'][i]
            (self.root / name).write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'dual selection'):
                desktop.validate(self.root, manifest=name)

    def test_pty_profile_rejects_scripted_components(self):
        name = 'packages/inputs/aether-desktop-pty.json'
        for variant in ('pty', 'zsh', 'display', 'modules'):
            path = f'packages/inputs/aether-desktop-{variant}.json'
            shutil.copyfile(ROOT / path, self.root / path)
        self.assertEqual(desktop.validate(self.root, manifest=name)['console'], 'filesystem-zsh-pty')
        for package, old in (('aether-terminal', 'client/draw-client.elf'),
                             ('go-command-client', 'command/go.elf'),
                             ('aether-desktop-owner', 'command/zsh-owner.raw')):
            data = json.loads((ROOT / name).read_bytes())
            next(p for p in data['packages'] if p['name'] == package)['files'][0]['input'] = old
            (self.root / name).write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'PTY selection'):
                desktop.validate(self.root, manifest=name)

    def test_zsh_selection_changes_only_the_owner(self):
        name = 'packages/inputs/aether-desktop-zsh.json'
        for file in (name, 'packages/inputs/aether-desktop-display.json', 'packages/inputs/aether-desktop-modules.json'):
            shutil.copyfile(ROOT / file, self.root / file)
        self.assertEqual(desktop.validate(self.root, manifest=name)['console'], 'filesystem-zsh')
        for change in ('owner', 'version', 'server'):
            data = json.loads((ROOT / name).read_bytes())
            packages = {p['name']: p for p in data['packages']}
            if change == 'owner':
                packages['aether-desktop-owner']['files'][0]['input'] = 'command/repeat-owner.raw'
            elif change == 'version':
                packages['aether-desktop-owner']['version'] = '4'
            else:
                packages['xvfb-aether']['files'][0]['input'] = 'server/Xvfb-session.elf'
            (self.root / name).write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'Zsh selection'):
                desktop.validate(self.root, manifest=name)

    def test_standalone_module_selection(self):
        name = 'packages/inputs/aether-desktop-modules.json'
        path = self.root / name
        shutil.copyfile(ROOT / name, path)
        self.assertEqual(desktop.validate(self.root, manifest=name)['desktop_files'], 36)
        for change in ('mode', 'dependency', 'source', 'omission', 'server', 'server-mode'):
            with self.subTest(change=change):
                data = json.loads((ROOT / name).read_bytes())
                packages = {p['name']: p for p in data['packages']}
                if change == 'mode':
                    packages['fvwm-mfl']['files'][0]['mode'] = '0644'
                elif change == 'server':
                    packages['xvfb-aether']['files'][0]['input'] = 'server/Xvfb.elf'
                elif change == 'server-mode':
                    packages['xvfb-aether']['files'][0]['mode'] = '0644'
                elif change == 'dependency':
                    packages['go-command-client']['depends'] = ['aether-desktop']
                elif change == 'source':
                    del data['desktop']['files']['fvwm/events.c']
                else:
                    data['packages'].remove(packages['fvwm-mfl'])
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    desktop.validate(self.root, manifest=name)


class InstalledInputs(unittest.TestCase):
    SLATE = 'packages/inputs/aether-desktop-installed-visible-slate.json'

    def slate_fixture(self, root):
        shutil.copytree(ROOT / 'packages/desktop', root / 'packages/desktop')
        for name in (self.SLATE,
                     'packages/inputs/installed/aether-slate-manager.argv',
                     'packages/inputs/installed/aether-decorations.fvwm'):
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)

    def test_slate_preserves_the_frozen_visible_selection(self):
        result = desktop.validate(manifest=self.SLATE)
        base = json.loads((ROOT / 'packages/inputs/aether-desktop-installed-visible.json').read_bytes())
        expected = copy.deepcopy(base)
        manager, command = expected['packages'][1], expected['packages'][3]
        manager['files'][1]['input'] = 'installed/aether-slate-manager.argv'
        manager['files'].insert(2, dict(input='installed/aether-decorations.fvwm',
            path='usr/local/share/fvwm3/aether-decorations.fvwm', mode='0644'))
        command['files'][0].update(input='installed/FvwmCommand', path='usr/local/bin/FvwmCommand')
        command['files'].append(dict(input='notices/go-command-client/COPYING.desktop',
            path='usr/share/licenses/go-command-client/COPYING.desktop', mode='0644'))
        data = json.loads((ROOT / self.SLATE).read_bytes())
        self.assertEqual(data, expected)
        self.assertEqual(sum(len(p['files']) for p in data['packages']), 131)
        self.assertEqual(result['packages'], [p['name'] for p in base['packages']])
        self.assertEqual(result['desktop'], 'prebuilt-unchecked')
        self.assertEqual(result['activation'], 'not-run')
        self.assertEqual(result['installation'], 'not-run')
        argv = (ROOT / 'packages/inputs/installed/aether-slate-manager.argv').read_bytes()
        prior = (ROOT / 'packages/inputs/installed/aether-visible-manager.argv').read_bytes()
        self.assertEqual(argv, prior +
            b'-c\nRead /usr/local/share/fvwm3/aether-decorations.fvwm\n')
        fragment = (ROOT / 'packages/inputs/installed/aether-decorations.fvwm').read_bytes()
        self.assertEqual(len(fragment), 1372)
        self.assertEqual(hashlib.sha256(fragment).hexdigest(),
            '428410f40b3e999109386ee14a99e93e8f273718fa4a1206d7adfbd81b5dfac3')

    def test_slate_rejects_mixed_inputs_and_omitted_notices(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.slate_fixture(root)
            path = root / self.SLATE
            raw = path.read_bytes()
            for before, after in (
                    (b'installed/FvwmCommand', b'installed/go-command-client'),
                    (b'usr/local/bin/FvwmCommand', b'usr/libexec/aether/go-command-client'),
                    (b'COPYING.desktop', b'LICENSE.desktop'),
                    (b'"fvwm-mfl"', b'"xvfb-aether"'),
                    (b'aether-installed-af-unix-v1', b'aether-development'),
                    (b'installed/aether-slate-manager.argv', b'installed/aether-visible-manager.argv')):
                with self.subTest(change=before):
                    path.write_bytes(raw.replace(before, after))
                    with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                        desktop.validate(root, manifest=self.SLATE)
            data = json.loads(raw)
            data['packages'][3]['files'].pop()
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                desktop.validate(root, manifest=self.SLATE)

    def test_slate_requires_exact_physical_fragment_and_arguments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.slate_fixture(root)
            self.assertEqual(desktop.validate(root, manifest=self.SLATE)['installation'], 'not-run')
            for name in ('aether-slate-manager.argv', 'aether-decorations.fvwm'):
                path = root / 'packages/inputs/installed' / name
                raw = path.read_bytes()
                for data in (raw[:-1], raw + b'\n', b'!' + raw[1:]):
                    path.write_bytes(data)
                    with self.assertRaisesRegex(ValueError, 'size mismatch|sha256 mismatch'):
                        desktop.validate(root, manifest=self.SLATE)
                path.unlink()
                with self.assertRaisesRegex(ValueError, 'missing regular input'):
                    desktop.validate(root, manifest=self.SLATE)
                path.symlink_to(ROOT / 'packages/inputs/installed' / name)
                with self.assertRaisesRegex(ValueError, 'symlink'):
                    desktop.validate(root, manifest=self.SLATE)
                path.unlink()
                path.write_bytes(raw)

    def test_installed_selection(self):
        manifest = 'packages/inputs/aether-desktop-installed.json'
        result = desktop.validate(manifest=manifest)
        self.assertEqual(result['launch_abi'], 'aether-installed-af-unix-v1')
        self.assertEqual(result['packages'], ['xvfb-aether', 'aether-desktop',
                                              'fvwm-mfl', 'go-command-client'])
        seen = set()
        paths = []
        for package in json.loads((ROOT / manifest).read_text())['packages']:
            self.assertTrue(set(package['depends']) <= seen)
            seen.add(package['name'])
            for item in package['files']:
                if item['mode'] == '0755':
                    paths.append(item['path'])
                else:
                    self.assertEqual(item['mode'], '0644')
                    self.assertTrue(item['path'].startswith('usr/share/licenses/'))
        self.assertEqual(paths, ['usr/libexec/aether/Xvfb', 'usr/local/bin/fvwm3',
                                 'usr/local/libexec/fvwm3/1.1.6/FvwmMFL',
                                 'usr/libexec/aether/go-command-client'])
        with self.assertRaisesRegex(ValueError, 'prebuilt manager'):
            desktop.validate(manifest=manifest, desktop=ROOT)

    def test_installed_visible_selection(self):
        manifest = 'packages/inputs/aether-desktop-installed-visible.json'
        result = desktop.validate(manifest=manifest)
        base = json.loads((ROOT / 'packages/inputs/aether-desktop-installed.json').read_text())
        data = json.loads((ROOT / manifest).read_text())
        self.assertEqual(result['launch_abi'], 'aether-installed-af-unix-v1')
        self.assertEqual(data['inputs'], base['inputs'])
        self.assertEqual(data['host_compiler'], base['host_compiler'])
        argv = data['packages'][1]['files'].pop(1)
        self.assertEqual(argv, dict(input='installed/aether-visible-manager.argv',
                                    path='usr/local/share/fvwm3/aether-visible-manager.argv',
                                    mode='0644'))
        raw = (ROOT / 'packages/inputs' / argv['input']).read_bytes()
        self.assertEqual(raw.split(b'\n'), [
            b'/usr/local/bin/fvwm3', b'-d', b':0', b'-c',
            b'ModulePath /usr/local/libexec/fvwm3/1.1.6', b'-c',
            b'Style * TileCascadePlacement, ClickToFocus', b''])
        self.assertEqual(data['packages'][:4], base['packages'])
        self.assertEqual(result['packages'], ['xvfb-aether', 'aether-desktop',
                                              'fvwm-mfl', 'go-command-client',
                                              'aether-display', 'aether-terminal'])
        self.assertEqual([p['depends'] for p in data['packages'][4:]],
                         [['xvfb-aether'], ['xvfb-aether']])
        self.assertEqual([p['files'] for p in data['packages'][4:]], [
            [dict(input='installed/aether-display',
                  path='usr/libexec/aether/aether-display', mode='0755')],
            [dict(input='installed/aether-terminal',
                  path='usr/local/bin/aether-terminal', mode='0755')]])
        with self.assertRaisesRegex(ValueError, 'prebuilt manager'):
            desktop.validate(manifest=manifest, desktop=ROOT)

    def test_installed_visible_requires_exact_argv(self):
        manifest = 'packages/inputs/aether-desktop-installed-visible.json'
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            shutil.copytree(ROOT / 'packages/desktop', root / 'packages/desktop')
            (root / manifest).parent.mkdir()
            shutil.copyfile(ROOT / manifest, root / manifest)
            with self.assertRaisesRegex(ValueError, 'missing regular input'):
                desktop.validate(root, manifest=manifest)
            argv = Path('packages/inputs/installed/aether-visible-manager.argv')
            (root / argv).parent.mkdir()
            data = (ROOT / argv).read_bytes()
            for value, reason in [(data[:-1], 'size mismatch'),
                                  (data.replace(b':0', b':1'), 'sha256 mismatch')]:
                (root / argv).write_bytes(value)
                with self.assertRaisesRegex(ValueError, reason):
                    desktop.validate(root, manifest=manifest)

    def test_installed_visible_rejects_mixed_inputs(self):
        manifest = 'packages/inputs/aether-desktop-installed-visible.json'
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            shutil.copytree(ROOT / 'packages/desktop', root / 'packages/desktop')
            path = root / manifest
            path.parent.mkdir()
            original = json.loads((ROOT / manifest).read_text())
            for change in ('terminal', 'dependency', 'abi'):
                with self.subTest(change=change):
                    data = copy.deepcopy(original)
                    if change == 'terminal':
                        data['packages'][-1]['files'][0]['input'] = 'client/dual-terminal.elf'
                    elif change == 'dependency':
                        data['packages'][-1]['depends'] = []
                    else:
                        data['launch_abi'] = 'aether-development'
                    path.write_text(json.dumps(data))
                    with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                        desktop.validate(root, manifest=manifest)

    def test_reject_diskless_substitution(self):
        manifest = 'packages/inputs/aether-desktop-installed.json'
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            shutil.copytree(ROOT / 'packages/desktop', root / 'packages/desktop')
            path = root / manifest
            path.parent.mkdir()
            path.write_text((ROOT / manifest).read_text().replace(
                'installed/Xvfb', 'server/Xvfb-modules.elf'))
            with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                desktop.validate(root, manifest=manifest)


if __name__ == '__main__':
    unittest.main()
