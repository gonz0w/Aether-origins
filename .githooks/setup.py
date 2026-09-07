#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Apply reviewed repository-local defaults; never set identity or remotes."""
import pathlib
import subprocess

settings = {
    'core.hooksPath': '.githooks',
    'core.autocrlf': 'false',
    'core.safecrlf': 'true',
    'user.useConfigOnly': 'true',
    'pull.ff': 'only',
    'fetch.prune': 'true',
    'push.default': 'simple',
    'push.autoSetupRemote': 'false',
    'merge.conflictStyle': 'zdiff3',
    'diff.algorithm': 'histogram',
    'transfer.fsckObjects': 'true',
    'fetch.fsckObjects': 'true',
    'receive.fsckObjects': 'true',
}
root = pathlib.Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip())
if pathlib.Path.cwd().resolve() != root.resolve():
    raise SystemExit('Run from the repository root after reviewing .githooks.')
old = subprocess.run(['git', 'config', '--local', '--get', 'core.hooksPath'], capture_output=True, text=True)
if old.returncode == 0 and old.stdout.strip() != '.githooks':
    raise SystemExit('Existing hooksPath differs; reconcile hooks before setup.')
for key in ('user.name', 'user.email'):
    subprocess.run(['git', 'config', '--get', key], check=True, stdout=subprocess.DEVNULL)
for key, value in settings.items():
    subprocess.run(['git', 'config', '--local', key, value], check=True)
for hook in ('pre-commit', 'commit-msg'):
    path = root / '.githooks' / hook
    path.chmod(path.stat().st_mode | 0o111)
print('Repository-local Git defaults installed; identity and remotes preserved.')
