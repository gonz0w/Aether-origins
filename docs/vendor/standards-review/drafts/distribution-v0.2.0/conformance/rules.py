# SPDX-License-Identifier: BSD-2-Clause
"""Draft record/observation consistency only; no device or memory implementation."""
import re


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def fields(obj, names):
    need(isinstance(obj, dict) and set(obj) == set(names.split()), 'fields')


def text(value):
    return isinstance(value, str) and bool(value.strip()) and '\0' not in value


def texts(value, nonempty=False):
    return isinstance(value, list) and (not nonempty or bool(value)) and all(text(x) for x in value) and len(set(value)) == len(value)


def pin(value):
    fields(value, 'path manifest_sha256')
    need(isinstance(value['path'], str) and re.fullmatch(r'(experience|foundations|distribution)/v\d+\.\d+\.\d+', value['path']), 'released path')
    need(isinstance(value['manifest_sha256'], str) and re.fullmatch('[0-9a-f]{64}', value['manifest_sha256']), 'manifest digest')


def record(obj):
    need(isinstance(obj, dict), 'record object')
    schema = obj.get('schema')
    if schema == 'aether-compatibility-draft-v1':
        fields(obj, 'schema subject revision owner profile synthetic interfaces')
        need(type(obj['synthetic']) is bool and isinstance(obj['interfaces'], list), 'compatibility shape')
        need(all(isinstance(obj[k], str) for k in ('subject', 'revision', 'owner', 'profile')), 'identity types')
        if obj['interfaces']:
            need(all(text(obj[k]) for k in ('subject', 'revision', 'owner', 'profile')), 'identity required')
        seen = set()
        for item in obj['interfaces']:
            fields(item, 'id requirements behavior verification evidence limits')
            need(text(item['id']) and item['id'] not in seen, 'interface identity')
            seen.add(item['id'])
            need(texts(item['requirements'], True) and texts(item['limits']), 'scope')
            need(item['behavior'] in ('proposed', 'unsupported', 'adapted', 'supported'), 'behavior')
            need(item['verification'] in ('not-tested', 'model-tested', 'host-tested', 'target-tested'), 'verification')
            need(texts(item['evidence']), 'evidence refs')
            tested = item['verification'] != 'not-tested'
            need(bool(item['evidence']) == tested, 'evidence/verification mismatch')
            need(item['behavior'] not in ('supported', 'adapted') or tested, 'unverified support')
            need(item['behavior'] != 'proposed' or item['verification'] in ('not-tested', 'model-tested'), 'proposal is not implementation')
            need(item['behavior'] != 'adapted' or bool(item['limits']), 'adaptation must name limits')
    elif schema == 'aether-evidence-draft-v1':
        fields(obj, 'schema status scope subject sources artifacts environment cases exclusions')
        need(obj['status'] in ('pending', 'complete') and obj['scope'] in ('model', 'host', 'target'), 'evidence status/scope')
        need(isinstance(obj['subject'], str) and texts(obj['exclusions']) and isinstance(obj['cases'], list), 'evidence shape')
        need(isinstance(obj['environment'], dict) and all(text(k) and text(v) for k, v in obj['environment'].items()), 'environment')
        for name in ('sources', 'artifacts'):
            need(isinstance(obj[name], list), 'hashed inputs')
            seen = set()
            for item in obj[name]:
                fields(item, 'path sha256')
                need(text(item['path']) and item['path'] not in seen and isinstance(item['sha256'], str) and re.fullmatch('[0-9a-f]{64}', item['sha256']), 'input identity')
                seen.add(item['path'])
        ids = set()
        expectations = set()
        for case in obj['cases']:
            fields(case, 'id expectation execution command oracle observed')
            need(text(case['id']) and case['id'] not in ids and case['expectation'] in ('pass', 'reject'), 'case identity')
            ids.add(case['id']); expectations.add(case['expectation'])
            need(case['execution'] in ('passed', 'failed', 'not-run', 'unknown', 'infrastructure-failed', 'timeout'), 'execution')
            need(isinstance(case['command'], list) and bool(case['command']) and all(text(arg) for arg in case['command']) and text(case['oracle']) and isinstance(case['observed'], str), 'case oracle')
            need(case['execution'] != 'passed' or case['observed'] == case['oracle'], 'oracle mismatch')
        if obj['status'] == 'complete':
            need(text(obj['subject']) and obj['sources'] and obj['artifacts'] and obj['environment'], 'missing evidence identity')
            need(expectations == {'pass', 'reject'} and all(c['execution'] == 'passed' for c in obj['cases']), 'missing/unexecuted positive or negative evidence')
    elif schema == 'aether-review-draft-v1':
        fields(obj, 'schema status proposal owners clauses reviews blocking_issues')
        need(obj['status'] in ('pending', 'changes-requested', 'accepted'), 'review status')
        need(isinstance(obj['proposal'], str) and texts(obj['owners']) and texts(obj['clauses']) and texts(obj['blocking_issues']) and isinstance(obj['reviews'], list), 'review shape')
        approved = set()
        for review in obj['reviews']:
            fields(review, 'owner reviewer clauses evidence decision')
            need(review['owner'] in obj['owners'] and text(review['reviewer']) and texts(review['clauses'], True) and set(review['clauses']) <= set(obj['clauses']) and text(review['evidence']), 'review identity/scope')
            need(review['decision'] in ('accepted', 'changes-requested'), 'decision')
            if review['decision'] == 'accepted' and set(review['clauses']) == set(obj['clauses']):
                approved.add(review['owner'])
        if obj['status'] == 'accepted':
            need(text(obj['proposal']) and texts(obj['owners'], True) and texts(obj['clauses'], True) and not obj['blocking_issues'] and approved == set(obj['owners']), 'missing owner acceptance')
            need(all(r['decision'] == 'accepted' for r in obj['reviews']), 'unresolved review')
    elif schema == 'aether-adoption-draft-v1':
        fields(obj, 'schema status consumer from_release to_release review clauses exceptions checks claim')
        need(obj['status'] in ('pending', 'complete') and obj['claim'] in ('documentation-only', 'scoped-runtime'), 'adoption status')
        need(isinstance(obj['consumer'], str) and isinstance(obj['review'], str) and texts(obj['clauses']) and texts(obj['exceptions']) and isinstance(obj['checks'], list), 'adoption shape')
        for name in ('from_release', 'to_release'):
            if obj[name] is not None:
                pin(obj[name])
        scopes = set()
        for check in obj['checks']:
            fields(check, 'scope result evidence')
            need(check['scope'] in ('integrity', 'host', 'target') and check['result'] in ('pass', 'fail', 'not-run', 'unknown') and text(check['evidence']), 'adoption check')
            if check['result'] == 'pass':
                scopes.add(check['scope'])
        if obj['status'] == 'complete':
            need(text(obj['consumer']) and text(obj['review']) and obj['to_release'] is not None and texts(obj['clauses'], True), 'incomplete adoption')
            need('integrity' in scopes and all(c['result'] == 'pass' for c in obj['checks']), 'unexecuted/failed adoption checks')
            need(obj['claim'] != 'scoped-runtime' or 'target' in scopes, 'documentation is not runtime evidence')
    else:
        raise ValueError('unknown schema')


def observation(obj):
    """Reject internally contradictory synthetic observations; trust no provenance."""
    need(isinstance(obj, dict), 'observation')
    kind = obj.get('kind')
    if kind == 'denied-mutation':
        fields(obj, 'kind authorized before after accepted')
        need(obj['authorized'] is False and obj['accepted'] is False and obj['before'] == obj['after'], 'denial changed state')
    elif kind == 'partial-transfer':
        fields(obj, 'kind requested accepted retry_offset outcome')
        need(all(type(obj[k]) is int and obj[k] >= 0 for k in ('requested', 'accepted', 'retry_offset')), 'byte counts')
        need(obj['accepted'] <= obj['requested'] and obj['retry_offset'] == obj['accepted'], 'prefix/retry mismatch')
        need(obj['outcome'] == 'partial' and 0 < obj['accepted'] < obj['requested'], 'partial outcome')
    elif kind == 'input-end':
        fields(obj, 'kind queued producers reader_closed result')
        need(type(obj['queued']) is int and obj['queued'] >= 0 and type(obj['producers']) is int and obj['producers'] >= 0 and type(obj['reader_closed']) is bool, 'stream state')
        expected = 'closed' if obj['reader_closed'] else 'data' if obj['queued'] else 'eof' if obj['producers'] == 0 else 'would-block'
        need(obj['result'] == expected, 'EOF/empty/closed confusion')
    elif kind == 'mode-restore':
        fields(obj, 'kind owner snapshot_owner revision snapshot_revision authorized applied')
        need(all(type(obj[k]) is int and obj[k] >= 0 for k in ('owner', 'snapshot_owner', 'revision', 'snapshot_revision')), 'mode identities')
        need(type(obj['authorized']) is bool and type(obj['applied']) is bool, 'mode flags')
        need(not obj['applied'] or (obj['authorized'] and obj['owner'] == obj['snapshot_owner'] and obj['revision'] == obj['snapshot_revision']), 'stale/unauthorized restore')
    elif kind == 'permission-accounting':
        fields(obj, 'kind before after permission readable_by_copy')
        need(type(obj['before']) is int and obj['before'] >= 0 and type(obj['after']) is int and obj['after'] == obj['before'] and obj['permission'] == 'NONE' and obj['readable_by_copy'] is False, 'PROT_NONE bypass or freed quota')
    elif kind == 'reuse':
        fields(obj, 'kind detached invalidated zeroed exposed')
        need(all(type(obj[k]) is bool for k in ('detached', 'invalidated', 'zeroed', 'exposed')), 'reuse flags')
        need(not obj['exposed'] or all(obj[k] for k in ('detached', 'invalidated', 'zeroed')), 'premature exposure')
    else:
        raise ValueError('unknown observation kind')
