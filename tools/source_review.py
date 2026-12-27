#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Report evidence gaps for the Origins catalog. No package execution."""
import errno
from contextlib import ExitStack
import hashlib
import json
import os
from pathlib import Path
import sys

from package_choices import SHA, TOKEN, read, require, unique
import source_store as store

ROOT = Path(__file__).resolve().parents[1]
# Drift checks against the reviewed metadata, never a signature or trust root.
CATALOG = 'b76a1bb627c387d72a9b259aa8e8ccb942b4e1cb624045e43d278392c5e7d147'
OBSERVATIONS = '69b26340dd0cdfb5888ed66916239788af2018f6b8f4254dc68a22e64163690f'
TUF_LIMIT = 1 << 30  # Signed target policy, independent of store capacity.


def children(directory):
    names = []
    with os.scandir(directory) as entries:
        for entry in entries:
            require(len(names) < 256 and TOKEN.fullmatch(entry.name)
                    and entry.is_dir(follow_symlinks=False), 'Unexpected catalog path')
            names.append(entry.name)
    return sorted(names)


def source_file(directory, name):
    with ExitStack() as stack:
        fd = store.regular(stack, name, directory)
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            data = stream.read(4097)
    require(len(data) <= 4096, 'Oversized source record')
    fields = unique([line.split('=', 1) for line in data.decode('ascii').splitlines()])
    size = store.identity(fields['source_hash'], fields['source_size'])
    require(fields['verification_result'] == 'defer'
            and fields['result_label'] == 'source-authenticity-not-proven',
            'Unexpected authentication status')
    return hashlib.sha256(data).hexdigest(), dict(
        fields, coverage='unknown', above_tuf_limit=size > TUF_LIMIT)


def sources():
    records = {}
    manifest = hashlib.sha256()
    with ExitStack() as stack:
        parent, name = store.parent_dir(stack, str(ROOT / 'packages/base'))
        base = store.directory(stack, name, parent)
        for package in children(base):
            with ExitStack() as package_stack:
                directory = store.directory(package_stack, package, base)
                versions = children(directory)
                require(versions, 'Missing package version')
                for version in versions:
                    require(len(records) < 256, 'Too many source records')
                    key = f'base/{package}/{version}'
                    with ExitStack() as files:
                        folder = store.directory(files, version, directory)
                        digest, records[key] = source_file(folder, 'source.kv')
                    manifest.update(f'{digest}  packages/{key}/source.kv\n'.encode())
    require(manifest.hexdigest() == CATALOG, 'Source catalog changed. Review the snapshot.')
    return records


def rust_llvm(receipt):
    return 'base/rust-llvm/' + receipt['rust_llvm_uncollected']


def catalog():
    records = sources()
    receipt = json.loads(read(ROOT / 'docs/evidence/catalog-03/observations.json',
                              32768, OBSERVATIONS), object_pairs_hook=unique)

    def index(name):
        path = f'packages/inputs/{name}.json'
        return json.loads(read(ROOT / path, 1024 * 1024, receipt['indices'][path]),
                          object_pairs_hook=unique)

    # The original receipt predates collection of the Rust fork.
    revision = receipt['rust_llvm_uncollected']
    require(records[rust_llvm(receipt)]['source_uri'] ==
            'https://codeload.github.com/rust-lang/llvm-project/tar.gz/' + revision,
            'Rust LLVM gitlink mismatch')
    consumers = {}
    for name, entry in receipt['consumers'].items():
        key = entry['record'].removeprefix('packages/').removesuffix('/source.kv')
        require(records[key]['source_hash'] == entry['archive_sha256'], 'Consumer pin mismatch')
        consumers[name] = key
        records[key]['coverage'] = 'partial' if entry['manifests'] else 'unknown'

    crates = index('crates')
    modules = index('modules')
    history = index('go-sums')
    grammar = index('helix-grammars')
    require(grammar['package'] == consumers['helix'], 'Grammar consumer mismatch')
    return records, receipt, consumers, crates, modules, history, grammar


def report():
    records, receipt, consumers, crates, modules, history, grammar = catalog()
    archives = grammar['archives']
    names = {name for row in archives for name in row['grammars']}
    excluded = grammar['selection']['except']
    dash, = (key for key in records if key.startswith('base/dash/'))
    counts = dict(candidates=len(records), deferred=len(records),
                  distinct_archives=len({r['source_hash'] for r in records.values()}),
                  above_tuf_limit=sum(r['above_tuf_limit'] for r in records.values()),
                  crate_versions=len(crates), module_requirements=len(modules),
                  checksum_history=len(history), grammar_archives=len(archives),
                  grammar_names=len(names), selected_names=len(names.difference(excluded)))
    return {
        'schema': 'origins-source-inventory-v1', 'decision': 'hold',
        'advisories': 'not-run', 'archive_verification': 'not-run',
        'reasons': ['source-authenticity-deferred', 'dependency-closure-unknown',
                    'advisories-not-assessed', 'toolchains-unassessed'],
        'catalog_sha256': CATALOG, 'receipt_sha256': OBSERVATIONS,
        'index_sha256': receipt['indices'], 'counts': counts, 'sources': records,
        'consumers': consumers,
        'toolchains': {name: consumers[name] for name in receipt['tools']},
        'rust_llvm_uncollected': None, 'rust_llvm': rust_llvm(receipt),
        'fzf': {
            'requirements': [r for r in modules if 'fzf' in r['required_by']],
            'checksum_history': [r for r in history if 'fzf' in r['checksums_in']],
        },
        'helix': {
            'crates': [r for r in crates if 'helix' in r['locks']],
            'requested_rust': '1.82.0', 'commit_coverage': 'unknown',
            'excluded': excluded,
            'gotmpl': next(r for r in archives if 'gotmpl' in r['grammars']),
        },
        'dash': {'source': dash, 'transport': records[dash]['source_uri'].split(':')[0],
                 'native_dependencies': 'unknown'},
    }


DESKTOP_LEDGER = '57561d005e1444a1396e835f02bcb7e46760b7deaae1c3612d406bf9b297f729'
DESKTOP_PAYLOADS = 'af2d0633bad770fa21b066ee7d9a4d545657f1048b6aee46f6c36a8d16f160f8'
DESKTOP_RECORDS = '963c9ead8bb08307e750d8613912d9c7b7be6c1c5be24733cee841d8a0ee4ff2'


def desktop_report():
    folder = ROOT / 'docs/evidence/desktop-installed'
    name = 'aether-desktop-installed.json'
    # Check the snapshot digest before using any ledger field.
    ledger = json.loads(read(folder / name, 32768, DESKTOP_LEDGER), object_pairs_hook=unique)
    base = {key.split('/')[1]: (key, row) for key, row in sources().items()}
    records = {}
    expected = {name}
    manifest = hashlib.sha256()
    with ExitStack() as stack:
        parent, leaf = store.parent_dir(stack, str(folder))
        directory = store.directory(stack, leaf, parent)
        for item in ledger['inputs']:
            path = item['record']
            _, _, package, version, _ = path.split('/')
            filename = package + '.kv'
            expected.add(filename)
            digest, fields = source_file(directory, filename)
            manifest.update(f'{digest}  {path}\n'.encode())
            require((fields['source_uri'], fields['source_hash'], fields['source_size']) ==
                    (item['uri'], item['sha256'], str(item['bytes'])), 'Desktop source mismatch')
            comparison = None
            if package in base:
                key, row = base[package]
                comparison = dict(record=key, uri=row['source_uri'], sha256=row['source_hash'],
                                  bytes=int(row['source_size']))
            records[f'desktop/{package}/{version}'] = dict(
                item, decision='hold', base_comparison=comparison)
        with os.scandir(directory) as entries:
            for entry in entries:
                require(entry.name in expected, 'Unexpected desktop evidence entry')
    require(manifest.hexdigest() == DESKTOP_RECORDS, 'Desktop source records changed')

    path = folder.parent / 'desktop-payloads/installed.json'
    receipt = json.loads(read(path, 16384, DESKTOP_PAYLOADS), object_pairs_hook=unique)
    require(receipt['schema'] == 'aether-desktop-payloads-v1'
            and receipt['manifest_sha256'] == DESKTOP_LEDGER
            and ledger['launch_abi'] == 'aether-installed-af-unix-v1',
            'Wrong desktop receipt or ledger')
    files = receipt['files']
    entries = [f for package in ledger['packages'] for f in package['files']]
    require(len(entries) == len(files) == len({f['path'] for f in entries})
            and {f['input'] for f in entries} == set(files)
            and all(SHA.fullmatch(digest) for digest in files.values()),
            'Desktop payload map mismatch')
    for entry in entries:
        entry['sha256'] = files[entry['input']]

    gaps = {
        'xvfb-aether': 'build-input-binding-and-toolchain-unresolved',
        'aether-desktop': 'manager-source-and-process-compatibility-unresolved',
        'fvwm-mfl': 'prebuilt-module-sources-and-notice-coverage-unknown',
        'go-command-client': 'client-build-closure-and-bootstrap-chain-unknown',
    }
    packages = []
    for package in ledger['packages']:
        key = package['name']
        executable, *notices = package['files']
        packages.append(dict(
            name=key, version=package['version'], depends=package['depends'],
            executable=executable, notices=notices, decision='hold', gap=gaps[key],
            review_sources=list(records) if key == 'xvfb-aether' else [],
            review_tools=['host_compiler'] if key == 'go-command-client' else [],
            prebuilt_manager=key in ('aether-desktop', 'fvwm-mfl'),
            source_to_payload='unknown', output_receipt='digest-map-matched'))
    return dict(schema='origins-installed-desktop-review-v1', decision='hold',
                snapshot='aff1bf5b1ed48bfe10bebb0e3bd0cc27c05ba795',
                payload_receipt_sha256=DESKTOP_PAYLOADS, payload_verification='not-run',
                ledger_sha256=DESKTOP_LEDGER, records_sha256=DESKTOP_RECORDS,
                base_catalog_sha256=CATALOG, launch_abi=ledger['launch_abi'],
                archive_verification='not-run', advisories='not-run',
                notice_review='not-run', dependency_closure='unknown',
                host_compiler=dict(ledger['host_compiler'], decision='hold'),
                sources=records, packages=packages)


VISIBLE_LEDGER = '6d7c6d9afaa0de36e5b7f63472b611a53056714b15553ce3d02a1c04b587cb46'
VISIBLE_PAYLOADS = 'efbd0eea7f1d682089500313b1fed682142da1bbd21beb540facbb659663997c'
TERMINAL_RECEIPT = 'fa5b5243aef334c37b41f2d4fab9d08600d9dac52fb72973f05e44768d10d0c5'


def visible_report():
    frozen = desktop_report()
    evidence = ROOT / 'docs/evidence'
    inputs = ROOT / 'packages/inputs'
    terminal = evidence / 'terminal-53'

    def pinned(path, limit, digest):
        return json.loads(read(path, limit, digest), object_pairs_hook=unique)

    ledger = pinned(inputs / 'aether-desktop-installed-visible.json', 32768, VISIBLE_LEDGER)
    receipt = pinned(evidence / 'desktop-payloads/installed-visible.json', 16384, VISIBLE_PAYLOADS)
    build = pinned(terminal / 'receipt.json', 16384, TERMINAL_RECEIPT)
    abi = pinned(ROOT / 'packages/desktop/visible-abi.json', 8192, build['abi_sha256'])
    read(terminal / 'terminal.map', 196608, build['map_sha256'])
    files = receipt['files']
    argv = 'installed/aether-visible-manager.argv'
    read(inputs / argv, 118, files[argv])
    require(ledger['launch_abi'] == frozen['launch_abi']
            and receipt['schema'] == 'aether-desktop-payloads-v1'
            and receipt['manifest_sha256'] == abi['manifest_sha256']
            == build['manifest_sha256'] == VISIBLE_LEDGER
            and abi['receipt_sha256'] == build['payload_receipt_sha256'] == VISIBLE_PAYLOADS,
            'Visible selection mismatch')
    require(build['desktop_commit'] == abi['desktop_revision']
            and build['aether_commit'] == abi['aether_revision']
            and build['desktop_files'] == abi['desktop_files']
            and build['desktop_files']['tools/maintenance/aether-visible-manager.argv'] == files[argv]
            and build['desktop_files']['aether/terminal/LICENSE'] == files['notices/aether/LICENSE']
            and build['private_sha256']['terminal.elf'] == files['installed/aether-terminal']
            and all(files[k] == v for k, v in abi['receipt_outputs'].items()),
            'Visible build evidence mismatch')

    require(dict(ledger['host_compiler'], decision='hold') == frozen['host_compiler']
            and ledger['inputs'] == [{k: row[k] for k in ('record', 'archive', 'sha256', 'bytes', 'uri')}
                                     for row in frozen['sources'].values()],
            'Visible source or compiler selection changed')
    packages = ledger['packages']
    current = {}
    for package in packages:
        package['decision'] = 'hold'
        for entry in package['files']:
            key = entry['input']
            current[key] = (package['name'], entry['path'], entry['mode'])
            entry['sha256'] = files[key]
    require(len(current) == len({row[1] for row in current.values()})
            == sum(len(p['files']) for p in packages) == 129 and current.keys() == files.keys(),
            'Visible file coverage mismatch')
    prior = {}
    for old, new in zip(frozen['packages'], packages):
        require(all(old[k] == new[k] for k in ('name', 'version', 'depends')),
                'Retained package changed')
        for entry in [old['executable'], *old['notices']]:
            key = entry['input']
            require(current[key] == (old['name'], entry['path'], entry['mode']),
                    'Retained ownership changed')
            prior[key] = entry['sha256']
    changed = sorted(k for k in prior if prior[k] != files[k])
    return dict(schema='origins-visible-desktop-comparison-v1', decision='hold',
                frozen_receipt_sha256=DESKTOP_PAYLOADS, ledger_sha256=VISIBLE_LEDGER,
                payload_receipt_sha256=VISIBLE_PAYLOADS, terminal_receipt_sha256=TERMINAL_RECEIPT,
                packages=packages, added=sorted(files.keys() - prior.keys()),
                changed=changed, unchanged=len(prior) - len(changed),
                payload_verification='not-run', source_authentication='not-run')


HELP = """Inventory the Origins source catalog offline.
Usage: python3 -B tools/source_review.py [--desktop-installed | --desktop-visible | --help | --version]
No arguments prints the private base inventory on stdout.
Options:
  --desktop-installed  Review the frozen installed desktop separately.
  --desktop-visible    Compare visible bindings with the frozen selection.
  --help       Show usage.
  --version    Show the report tool version.
Example:
  python3 -B tools/source_review.py
All inputs stay on hold. See docs/DEVELOPMENT.md for scope and recovery.
"""


def main(args):
    if args == ['--help']:
        print(HELP, end='')
    elif args == ['--version']:
        print('Origins source inventory 0.1.0')
    elif args not in ([], ['--desktop-installed'], ['--desktop-visible']):
        print('[FAILED] Unexpected arguments. See --help.', file=sys.stderr)
        return 64
    else:
        try:
            review = {'--desktop-installed': desktop_report, '--desktop-visible': visible_report}
            result = review[args[0]]() if args else report()
            output = json.dumps(result, sort_keys=True, indent=2)
        except (ValueError, KeyError, store.StoreError) as error:
            print('[BLOCKED]', ascii(str(error)), 'Check pinned metadata.', file=sys.stderr)
            return 2
        except OSError as error:
            blocked = error.errno in (errno.ENOENT, errno.ENOTDIR, errno.ELOOP)
            print('[BLOCKED]' if blocked else '[FAILED]', ascii(str(error)),
                  'Check catalog paths and permissions.', file=sys.stderr)
            return 2 if blocked else 1
        print(output)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        print('[CANCELLED] Discard incomplete output and retry.', file=sys.stderr)
        sys.exit(130)
