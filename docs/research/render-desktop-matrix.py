#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Render inert feasibility data; never load or execute donor recipe code."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'docs/research/desktop-poc.json'
DEST = ROOT / 'docs/research/DESKTOP-POC-MATRIX.md'

def render():
    data = json.loads(SOURCE.read_text())
    refs = json.loads((ROOT / data['reference_index']).read_text())
    assert data['schema'] == 'origins-desktop-feasibility-v1'
    assert data['builds_authorized'] is False and data['build_gate'] == 'GPU'
    assert data['complete_dependency_closure'] is False
    gates = {g['id'] for g in data['gates']}
    ids = set()
    groups = {name: [] for name in ('core-apps','terminal-tools','wayland-tools','support','foundations','alternatives','later-poc','deferred')}
    for row in data['packages']:
        assert row['id'] not in ids
        ids.add(row['id'])
        assert not row['admitted'] and not row['build_ready']
        assert row['selected_version'] is None and row['source_archive_sha256'] is None
        assert 'GPU' in row['required_gates'] and set(row['required_gates']) <= gates
        assert row['first_native_witness'] and row['negative_witness'] and row['port_work']
        if row['reference_id']:
            ref = refs[row['reference_id']]
            assert ref['path'] == row['reference_path']
            path = Path(ref['path'])
            assert not path.is_absolute() and '..' not in path.parts
            assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == row['reference_sha256'] == ref['sha256']
        else:
            assert row['id'] == 'xwayland' and row['category'] == 'deferred'
        groups[row['category']].append(row)
    assert set(data['preferred_application_path']) <= ids
    assert next(r for r in data['packages'] if r['id']=='xwayland')['category']=='deferred'
    text = ['# Native desktop POC feasibility matrix', '',
            'Generated from [desktop-poc.json](desktop-poc.json) by',
            '`python3 docs/research/render-desktop-matrix.py`. Original analysis: BSD-2-Clause.', '',
            'Read the [scope, recommendation and gates](DESKTOP-POC.md) first. All entries are',
            'research-only and native execution is **NOT RUN**. No versions or distfiles are',
            'selected. Effort is a qualitative porting inference, not a schedule. The rows',
            'are a candidate/dependency outline, not 58 packages to install or complete closure.', '',
            'Every entry requires the GPU build gate plus its listed native prerequisites.',
            'Detailed host tools, target dependencies, donor versions/licenses and positive/',
            'negative native witnesses are in the JSON. Donor references are inert snapshots.', '']
    def cell(value):
        return value.replace('|','\\|').replace('\n',' ')
    for group, rows in groups.items():
        text += ['## ' + group.replace('-',' ').title(), '',
                 '| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |',
                 '| --- | --- | --- | --- | --- |']
        for row in rows:
            name='['+row['id']+']('+row['upstream_home']+')' if row['upstream_home'] else row['id']
            text.append('| '+ ' | '.join([name,cell(row['role']),cell(row['port_work']),', '.join(g for g in row['required_gates'] if g!='GPU'),row['effort']])+' |')
        text.append('')
    text += ['## Gate ownership', '', '| Gate | Owner | Required evidence / decision |','| --- | --- | --- |']
    for gate in data['gates']:
        text.append('| '+' | '.join([gate['id'],gate['owner'],cell(gate['requirement'])])+' |')
    return '\n'.join(text)+'\n'

if __name__ == '__main__':
    output = render()
    if sys.argv[1:] == ['--check']:
        if not DEST.is_file() or DEST.read_text() != output:
            sys.exit('Feasibility matrix is missing or stale')
        print('PASS: 58 inert entries, bound references, NVIDIA gate and deferred Xwayland; no native claim')
    elif not sys.argv[1:]:
        DEST.write_text(output)
    else:
        sys.exit('Usage: render-desktop-matrix.py [--check]')
