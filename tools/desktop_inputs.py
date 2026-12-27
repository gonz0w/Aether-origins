#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Compare inert desktop development records with explicit local input bytes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r'[0-9a-f]{64}')
FIELDS = {'record_type', 'source_uri', 'source_kind', 'source_hash_alg',
          'source_hash', 'source_size', 'verification_result', 'result_label'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def relative(value):
    require(isinstance(value, str) and value and '\\' not in value,
            'invalid relative input path')
    parts = value.split('/')
    require(not value.startswith('/') and all(p not in ('', '.', '..') for p in parts),
            'unsafe relative input path')
    return Path(*parts)


def physical(root, name):
    root = Path(root).absolute()
    path = root / relative(name)
    require(all(not p.is_symlink() for p in [path, *path.parents]),
            'symlink input ' + name)
    require(path.is_file() and stat.S_ISREG(path.stat().st_mode),
            'missing regular input ' + name)
    return path


def checksum(root, name, expected, size=None):
    require(isinstance(expected, str) and SHA.fullmatch(expected), 'invalid sha256')
    path = physical(root, name)
    if size is not None:
        require(type(size) is int and size >= 0, 'invalid input size')
        require(path.stat().st_size == size, 'size mismatch ' + name)
    with path.open('rb') as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
        actual = digest.hexdigest()
    require(actual == expected, 'sha256 mismatch ' + name)


def record(root, name):
    path = relative(name)
    require(len(path.parts) == 5 and path.parts[:2] == ('packages', 'desktop')
            and path.name == 'source.kv', 'unexpected desktop record path')
    text = physical(root, name).read_text('ascii')
    require(len(text) <= 4096, 'oversized source record')
    result = {}
    for line in text.splitlines():
        require('=' in line, 'invalid source field')
        key, value = line.split('=', 1)
        require(key not in result, 'duplicate source field')
        result[key] = value
    require(result.keys() == FIELDS, 'unexpected source fields')
    require(result['record_type'] == 'source' and result['source_kind'] == 'release-archive'
            and result['source_hash_alg'] == 'sha256', 'unexpected source kind')
    require(result['verification_result'] == 'defer'
            and result['result_label'] == 'source-authenticity-not-proven',
            'source authenticity remains deferred')
    return result


def display_selection(modules):
    """Derive the only allowed delta from the reviewed modules ledger."""
    import copy
    data = copy.deepcopy(modules)
    packages = data['packages']
    index = next(i for i, p in enumerate(packages) if p['name'] == 'xvfb-aether')
    server = packages[index]
    require(server['files'][0]['input'] == 'server/Xvfb-modules.elf', 'unexpected modules server')
    server['files'][0]['input'] = 'server/Xvfb-repeat.elf'
    server['depends'].append('aether-display')
    owner = next(p for p in packages if p['name'] == 'aether-desktop-owner')
    require(owner['version'] == '1' and owner['files'][0]['input'] == 'command/owner.raw',
            'unexpected modules owner')
    owner['version'] = '4'
    owner['files'][0]['input'] = 'command/repeat-owner.raw'
    packages.insert(index, dict(name='aether-display', version='3.0-dev', depends=[], files=[
        dict(input='display/repeat.elf', path='usr/libexec/aether-development/aether-display',
             mode='0755'),
        dict(input='display/LICENSE', path='usr/share/licenses/aether-display/LICENSE',
             mode='0644')]))
    return data


def zsh_selection(display):
    import copy
    data = copy.deepcopy(display)
    owner = next(p for p in data["packages"] if p["name"] == "aether-desktop-owner")
    owner["version"] = "5"
    owner["files"][0]["input"] = "command/zsh-owner.raw"
    return data


def pty_selection(zsh):
    """Keep the reviewed server and replace only the scripted session roles."""
    import copy
    data = copy.deepcopy(zsh)
    packages = {p['name']: p for p in data['packages']}
    client = packages['aether-window-check']
    client.update(name='aether-terminal', version='1')
    client['files'][0].update(input='client/terminal.elf', path='usr/local/bin/aether-terminal')
    client['files'][1]['path'] = 'usr/share/licenses/aether-terminal/COPYRIGHT.musl'
    helper = packages['go-command-client']
    helper['version'] = '1.1.6-pty'
    helper['files'][0]['input'] = 'command/go-terminal.elf'
    owner = packages['aether-desktop-owner']
    owner['depends'][owner['depends'].index('aether-window-check')] = 'aether-terminal'
    owner['version'] = '6'
    owner['files'][0]['input'] = 'command/pty-owner.raw'
    data['remaining']['external_runtime'].remove('terminal')
    return data


def dual_selection(pty):
    """Two isolated instances consume one packaged terminal executable."""
    import copy
    data = copy.deepcopy(pty)
    packages = {p['name']: p for p in data['packages']}
    for name, version, source in (
            ('aether-terminal', '2', 'client/dual-terminal.elf'),
            ('go-command-client', '1.1.6-dual', 'command/go-dual.elf'),
            ('aether-desktop-owner', '7', 'command/dual-owner.raw')):
        packages[name]['version'] = version
        packages[name]['files'][0]['input'] = source
    return data


def menu_selection(dual):
    """Only the menu manager, terminal worker and dispatcher change."""
    import copy
    data = copy.deepcopy(dual)
    packages = {p['name']: p for p in data['packages']}
    for name, version, source in (
            ('aether-desktop', '1.1.6-menu', 'command/fvwm3-menu'),
            ('aether-terminal', '3', 'client/menu-terminal.elf'),
            ('aether-desktop-owner', '8', 'command/menu-owner.raw')):
        packages[name]['version'] = version
        packages[name]['files'][0]['input'] = source
    return data


def vt_selection(menu):
    """The VT selection changes only the terminal executable."""
    import copy
    data = copy.deepcopy(menu)
    terminal = next(p for p in data['packages'] if p['name'] == 'aether-terminal')
    terminal['version'] = '6'
    terminal['files'][0]['input'] = 'client/vt-terminal.elf'
    return data


def validate(root=ROOT, archives=None, desktop=None, host_go=None,
             manifest="packages/inputs/aether-desktop.json", client_overlay=None):
    raw = physical(root, manifest).read_bytes()
    data = json.loads(raw)
    if manifest == 'packages/inputs/aether-desktop-vt.json':
        base = 'packages/inputs/aether-desktop-menu.json'
        menu = json.loads(physical(root, base).read_text())
        require(data == vt_selection(menu), 'VT selection differs from approved delta')
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result['console'] = 'filesystem-zsh-vt'
        return result
    if manifest == 'packages/inputs/aether-desktop-menu.json':
        base = 'packages/inputs/aether-desktop-dual.json'
        dual = json.loads(physical(root, base).read_text())
        require(data == menu_selection(dual), 'menu selection differs from approved delta')
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result['console'] = 'filesystem-zsh-menu'
        return result
    if manifest == 'packages/inputs/aether-desktop-dual.json':
        base = 'packages/inputs/aether-desktop-pty.json'
        pty = json.loads(physical(root, base).read_text())
        require(data == dual_selection(pty), 'dual selection differs from approved delta')
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result['console'] = 'filesystem-zsh-dual'
        return result
    if manifest == 'packages/inputs/aether-desktop-pty.json':
        base = 'packages/inputs/aether-desktop-zsh.json'
        zsh = json.loads(physical(root, base).read_text())
        require(data == pty_selection(zsh), 'PTY selection differs from approved delta')
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result['console'] = 'filesystem-zsh-pty'
        return result
    if manifest == "packages/inputs/aether-desktop-zsh.json":
        base = "packages/inputs/aether-desktop-display.json"
        display = json.loads(physical(root, base).read_text())
        require(data == zsh_selection(display), "Zsh selection differs from approved delta")
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result["console"] = "filesystem-zsh"
        return result
    if manifest == 'packages/inputs/aether-desktop-display.json':
        base = 'packages/inputs/aether-desktop-modules.json'
        modules = json.loads(physical(root, base).read_text())
        require(data == display_selection(modules), 'display selection differs from approved delta')
        result = validate(root, archives, desktop, host_go, base, client_overlay)
        result['display'] = 'separate-service'
        return result
    require(data['schema'] == 'aether-desktop-development-v1', 'unexpected desktop schema')
    require(isinstance(data['inputs'], list) and data['inputs'], 'empty desktop inputs')
    records, names = set(), set()
    for item in data['inputs']:
        require(item.keys() == {'record', 'archive', 'sha256', 'bytes', 'uri'},
                'unexpected archive fields')
        name = item['archive']
        require(len(relative(name).parts) == 1, 'archive must be a basename')
        require(item['record'] not in records and name not in names, 'duplicate input')
        records.add(item['record'])
        names.add(name)
        row = record(root, item['record'])
        require(isinstance(item['sha256'], str) and SHA.fullmatch(item['sha256']),
                'invalid archive sha256')
        require(type(item['bytes']) is int and item['bytes'] > 0, 'invalid archive size')
        require(isinstance(item['uri'], str) and item['uri'].startswith('https://'),
                'invalid archive URI')
        require((row['source_uri'], row['source_hash'], row['source_size']) ==
                (item['uri'], item['sha256'], str(item['bytes'])),
                'source record differs from inventory ' + item['record'])
        if archives is not None:
            checksum(archives, name, item['sha256'], item['bytes'])
    actual = {p.relative_to(root).as_posix() for p in
              Path(root).glob('packages/desktop/*/*/source.kv')}
    require(records == actual, 'desktop record membership differs')
    if manifest in ('packages/inputs/aether-desktop-installed.json',
                    'packages/inputs/aether-desktop-installed-visible.json',
                    'packages/inputs/aether-desktop-installed-visible-slate.json'):
        # The two manager images come from a separate reviewed package build.
        # Do not report a diskless source tree or overlay as their provenance.
        require(desktop is None and client_overlay is None, 'installed selection uses prebuilt manager')
        pins = {
            'aether-desktop-installed.json':
                '626066d5f9cdeca1e06aa22f2321d42ef7aa05455fd89f090ef7cf0b5af0c9bd',
            'aether-desktop-installed-visible.json':
                '6d7c6d9afaa0de36e5b7f63472b611a53056714b15553ce3d02a1c04b587cb46',
            'aether-desktop-installed-visible-slate.json':
                '04eb0766e3571c305037f34e0640c757b7f8dbf1a6def104c265ec6080072f98',
        }
        pin = pins[Path(manifest).name]
        require(hashlib.sha256(raw).hexdigest() == pin,
                'installed selection sha256 mismatch')
        if manifest.endswith('-visible.json'):
            checksum(root, 'packages/inputs/installed/aether-visible-manager.argv',
                     '9e2e8466b558568a0f395e4d14405dd39a2040bcd3f61f0a446ceb9d86dc872a', 118)
        elif manifest.endswith('-visible-slate.json'):
            checksum(root, 'packages/inputs/installed/aether-slate-manager.argv',
                     '77b3385079ceec9a9e2b2e9562597bbc62fcaf11f3694f258d5578f26fde1bfd', 173)
            checksum(root, 'packages/inputs/installed/aether-decorations.fvwm',
                     '428410f40b3e999109386ee14a99e93e8f273718fa4a1206d7adfbd81b5dfac3', 1372)
        host = data['host_compiler']
        if host_go is not None:
            checksum(host_go, host['archive'], host['sha256'], host['bytes'])
        return dict(schema='origins-desktop-input-check-v1', launch_abi=data['launch_abi'],
                    source_records=len(records), packages=[p['name'] for p in data['packages']],
                    archives='matched' if archives is not None else 'not-checked',
                    host_compiler='matched' if host_go is not None else 'not-checked',
                    desktop='prebuilt-unchecked', authenticity='deferred',
                    installation='not-run', activation='not-run')
    source = data['desktop']
    require(isinstance(source['commit'], str) and re.fullmatch('[0-9a-f]{40}', source['commit']),
            'invalid desktop source commit')
    require(isinstance(source['files'], dict) and source['files'], 'empty desktop files')
    for name, sha in source['files'].items():
        relative(name)
        require(isinstance(sha, str) and SHA.fullmatch(sha), 'invalid desktop file sha256')
        if desktop is not None:
            checksum(desktop, name, sha)
    host = data['host_compiler']
    require(len(relative(host['archive']).parts) == 1, 'invalid host archive name')
    require(isinstance(host['sha256'], str) and SHA.fullmatch(host['sha256']),
            'invalid host compiler sha256')
    require(type(host['bytes']) is int and host['bytes'] > 0, 'invalid host compiler size')
    if host_go is not None:
        checksum(host_go, host['archive'], host['sha256'], host['bytes'])
    result = dict(schema='origins-desktop-input-check-v1',
                source_records=len(records), desktop_files=len(source['files']),
                archives='matched' if archives is not None else 'not-checked',
                desktop='matched' if desktop is not None else 'not-checked',
                host_compiler='matched' if host_go is not None else 'not-checked',
                authenticity='deferred', installation='not-run', activation='not-run')
    if manifest == 'packages/inputs/aether-desktop-modules.json':
        require('client_overlay' in source, 'standalone profile needs the Desktop overlay')
        packages = {p['name']: p for p in data['packages']}
        module = dict(name='fvwm-mfl', version='1.1.6-dev', depends=['aether-desktop'],
                      files=[dict(input='command/FvwmMFL', mode='0755',
                                  path='usr/local/libexec/fvwm3/1.1.6/FvwmMFL')])
        require(packages.get('fvwm-mfl') == module, 'standalone module package changed')
        require(packages.get('go-command-client', {}).get('depends') == ['fvwm-mfl'],
                'Go needs the standalone module')
        require({'fvwm/events.c', 'fvwm/module_list.c', 'fvwm/module_runtime.c',
                 'fvwm/module_interface.c', 'fvwm/fvwm3.c', 'modules/FvwmMFL/FvwmMFL.c',
                 'modules/FvwmMFL/stream.c', 'libs/Module.c'} <= source['files'].keys(),
                'standalone Desktop sources missing')
    if 'client_overlay' in source:
        overlay = source['client_overlay']
        require(overlay['receipt'] == 'desktop-overlay/receipt.json', 'unexpected overlay receipt path')
        require(SHA.fullmatch(overlay['receipt_sha256']) and SHA.fullmatch(overlay['overlay_sha256']),
                'invalid overlay identity')
        require(isinstance(overlay['notices'], dict) and overlay['notices'], 'missing overlay notices')
        for name, row in overlay['notices'].items():
            relative(name)
            require(name.startswith('sysroot/usr/share/licenses/'), 'unexpected overlay notice path')
            require(SHA.fullmatch(row['sha256']) and type(row['bytes']) is int and row['bytes'] > 0,
                    'invalid overlay notice identity')
        packages = {p['name']: p for p in data['packages']}
        require(len(packages) == len(data['packages']), 'duplicate package')
        require('mfl-command-peer' not in packages and 'xcb-input-check' not in packages,
                'previous profile executable in live selection')
        baseline = json.loads(physical(root, 'packages/inputs/aether-desktop.json').read_text())
        require(data['inputs'] == baseline['inputs'] and data['host_compiler'] == baseline['host_compiler'],
                'live source or compiler selection changed')
        for package in baseline['packages']:
            if (manifest == 'packages/inputs/aether-desktop-modules.json'
                    and package['name'] == 'xvfb-aether'):
                # Only the five-worker server has the larger private heap.
                # Compare every path, mode, notice and dependency as before.
                for row in package['files']:
                    if row['input'] == 'server/Xvfb.elf':
                        row['input'] = 'server/Xvfb-modules.elf'
            if package['name'] not in ('mfl-command-peer', 'go-command-client', 'xcb-input-check'):
                require(packages.get(package['name']) == package, 'live dependency package changed')
        entries = {row['input']: row for row in packages['aether-desktop']['files']}
        for name in overlay['notices']:
            require(entries.get('desktop-overlay/' + name) == dict(input='desktop-overlay/' + name,
                    path='usr/share/licenses/aether-desktop/linked/' + name.removeprefix('sysroot/usr/share/licenses/'),
                    mode='0644'), 'omitted or changed overlay notice')
        result['client_overlay'] = 'not-checked'
        result['overlay_notices'] = len(overlay['notices'])
        if client_overlay is not None:
            checksum(client_overlay, 'receipt.json', overlay['receipt_sha256'])
            receipt = json.loads(physical(client_overlay, 'receipt.json').read_text())
            require(receipt['overlay_sha256'] == overlay['overlay_sha256'], 'overlay selection changed')
            notices = {name: row for name, row in receipt['files'].items()
                       if name.startswith('sysroot/usr/share/licenses/')}
            require(notices == overlay['notices'], 'overlay notice membership changed')
            for name, row in receipt['files'].items():
                checksum(client_overlay, name, row['sha256'], row['bytes'])
            result['client_overlay'] = 'matched'
    elif client_overlay is not None:
        raise ValueError('selected manifest has no client overlay')
    return result



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', default='packages/inputs/aether-desktop.json',
                        help='relative path of the explicitly selected development ledger')
    parser.add_argument('--client-overlay', type=Path, help='local linked client overlay with receipt.json')
    parser.add_argument('--archives', type=Path, help='local directory of source archives')
    parser.add_argument('--desktop', type=Path, help='local Desktop tree for pinned file comparison')
    parser.add_argument('--host-go', type=Path, help='local directory of the host compiler archive')
    args = parser.parse_args()
    try:
        result = validate(archives=args.archives, desktop=args.desktop, host_go=args.host_go, manifest=args.manifest,
                          client_overlay=args.client_overlay)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, 'desktop input check failed: ' + str(error) + '\n')
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
