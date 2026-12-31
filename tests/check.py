#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Offline scaffold checks; not a source-repository trust verifier."""
import ast
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def checked_path(base, name):
    relative = Path(name)
    require(not relative.is_absolute() and '..' not in relative.parts,
            'unsafe inventory path: ' + name)
    path = base / relative
    require(all(not part.is_symlink() for part in [path, *path.parents]),
            'symlink inventory path: ' + name)
    require(path.is_file(), 'missing file: ' + name)
    return path

def walk_error(error):
    raise error


def check_markdown_links(root):
    # Prune root-only private directories before descent, even without Git.
    private = {'work', 'distfiles', 'stage', 'logs', 'secrets', '.jj', '.tmp'}
    for directory, dirs, files in os.walk(root, onerror=walk_error):
        folder = Path(directory)
        skip = {'.git', 'vendor', '__pycache__'}
        if folder == root:
            skip.update(private)
        dirs[:] = [name for name in dirs if name not in skip]
        for name in files:
            path = folder / name
            if not path.match('*.md'):
                continue
            rel = path.relative_to(root)
            for target in re.findall('\\[[^\\]]*\\]\\(([^)]+)\\)', path.read_text()):
                if '://' in target or target.startswith('#'):
                    continue
                destination = (path.parent / target.split('#')[0]).resolve()
                if not destination.is_relative_to(root):
                    continue  # Explicit sibling navigation is not an offline dependency.
                require(destination.is_file(), 'broken local file link: ' + str(rel) + ': ' + target)


def discover_recipes(root):
    recipes = []
    for path in root.glob('packages/*/*/*/phases.sh.in'):
        require(len(recipes) < 128, 'oversized draft recipe set')
        recipes.append(path)
    require(recipes, 'missing draft recipe set')
    return sorted(recipes)


def package_groups(source):
    # Match check_coverage.py discovery. Spread related, often costly cases out.
    names = sorted(cls.name + '.' + method.name
                   for cls in ast.parse(source).body if isinstance(cls, ast.ClassDef)
                   for method in cls.body
                   if isinstance(method, ast.FunctionDef) and method.name.startswith('test_'))
    require(names and len(set(names)) == len(names), 'missing or duplicate package tests')
    count = (len(names) + 5) // 6
    return [names[offset::count] for offset in range(count)]


def run_package_tests():
    # Only these first-party suites use independent private recipe fixtures.
    jobs = [(path, group) for path in ('tests/test_package_drafts.py', 'tests/test_choices.py')
            for group in package_groups((ROOT / path).read_text())]
    with ThreadPoolExecutor(max_workers=4) as pool:
        pending = {pool.submit(subprocess.run, [sys.executable, '-B', path, *group],
                               check=True, timeout=60, cwd=ROOT): group for path, group in jobs}
        try:
            for job in as_completed(pending):
                job.result()
                print('Passed package tests:', *pending[job], flush=True)
        finally:
            for job in pending:
                job.cancel()


def main():
    subprocess.run([sys.executable, '-B', 'tests/test_markdown_links.py'],
                   check=True, timeout=60, cwd=ROOT)
    draft_recipes = discover_recipes(ROOT)
    recipe_names = []
    for path in draft_recipes:
        name = path.relative_to(ROOT).as_posix()
        checked_path(ROOT, name)
        recipe_names.append(name)
        subprocess.run(['sh', '-n', name], check=True, timeout=60, cwd=ROOT)
    # Static inspection only: never source a recipe or invoke make, including -n.
    subprocess.run(['shellcheck', '-s', 'sh', 'tests/check.sh',
                    'tools/source-store.sh', *recipe_names],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/test_source_store.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_package_groups.py'],
                   check=True, timeout=60, cwd=ROOT)
    run_package_tests()
    subprocess.run([sys.executable, '-B', 'tests/test_puff.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_source_review.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_quarantine.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_reconstruction.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_verify_cpython.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_source_confidence.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_advisory_snapshots.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_desktop_inputs.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_source_coverage.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_version_review.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_decision_draft.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_recovery_policy.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_withdrawal.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, '-B', 'tests/test_build_evidence.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/test_dash_intake.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/test_make_intake.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/test_toybox_intake.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/test_import_sources.py'],
                   check=True, timeout=60, cwd=ROOT)
    subprocess.run([sys.executable, 'tests/check_coverage.py'],
                   check=True, timeout=60, cwd=ROOT)
    for stem in ('standards', 'experience', 'distribution'):
        subprocess.run([sys.executable, str(ROOT / 'docs' / ('check-' + stem + '.py'))],
                       check=True, timeout=60, cwd=ROOT)
    snapshot = json.loads((ROOT / 'docs/standards-review.json').read_text())
    base = ROOT / 'docs/vendor/standards-review'
    names = set()
    for item in snapshot['files']:
        require(item['path'] not in names, 'duplicate snapshot path')
        names.add(item['path'])
        path = checked_path(base, item['path'])
        require(hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'],
                'review snapshot drift: ' + item['path'])
    require(names == {p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()},
            'review snapshot inventory mismatch')
    receipt = json.loads((base / 'docs/approvals/2026-09-05-drafts.json').read_text())
    for item in receipt['files']:
        path = checked_path(base, item['path'])
        require(hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'],
                'approval receipt drift: ' + item['path'])
    inventory = json.loads((ROOT / 'docs/development-inventory.json').read_text())
    require(inventory['schema'] == 'aether-documentation-coverage-v1', 'inventory schema')
    require(inventory['entries'], 'empty coverage inventory')
    seen = set()
    for item in inventory['entries']:
        require(item['id'] not in seen, 'duplicate coverage id')
        seen.add(item['id'])
        require(item['status'] in ('draft', 'blocked', 'verified', 'excluded'), 'coverage status')
        for name in item['documents'] + item['evidence']:
            checked_path(ROOT, name)
        if item['status'] in ('verified', 'excluded'):
            require(item['revision'] and item['reviewer'] and item['evidence'],
                    'unsupported review claim')
    check_markdown_links(ROOT)
    print('PASS: offline pins, reference cases, approval bytes, inventory and local file links')
    print('NOT RUN: authenticated trust, deployment, native integration, independent review')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
