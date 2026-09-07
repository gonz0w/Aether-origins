"""Offline reference rules only: no processes, crypto, I/O authority or native ABI."""
import json
import math
import re

IDENT = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,63}\Z')
DIGEST = re.compile(r'[0-9a-f]{64}\Z')
ENV = re.compile(r'[A-Za-z_][A-Za-z0-9_]*\Z')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def ident(value):
    return isinstance(value, str) and bool(IDENT.fullmatch(value))


def bounded_text(value):
    return isinstance(value, str) and '\0' not in value and len(value.encode('utf-8')) <= 4096


def pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, 'duplicate-key')
        result[key] = value
    return result


def descriptor(raw):
    require(isinstance(raw, bytes) and len(raw) <= 65536, 'descriptor-size')
    obj = json.loads(raw.decode('utf-8'), object_pairs_hook=pairs,
                     parse_constant=lambda _: require(False, 'nonfinite-json'))
    fields = {'schema', 'id', 'package', 'executable_sha256', 'target', 'argv', 'environment',
              'kind', 'requires', 'after', 'readiness', 'restart', 'authority_requests'}
    require(isinstance(obj, dict) and set(obj) == fields, 'descriptor-fields')
    require(obj['schema'] == 'aether-service-experiment-v1', 'descriptor-version')
    require(all(ident(obj[k]) for k in ['id', 'package', 'target']), 'identity')
    require(isinstance(obj['executable_sha256'], str) and bool(DIGEST.fullmatch(obj['executable_sha256'])), 'digest')
    require(isinstance(obj['argv'], list) and 1 <= len(obj['argv']) <= 16 and all(bounded_text(v) for v in obj['argv']) and obj['argv'][0] != '', 'argv')
    env = obj['environment']
    require(isinstance(env, dict) and len(env) <= 16 and all(ENV.fullmatch(k) and bounded_text(v) for k, v in env.items()), 'environment')
    require(obj['kind'] in ['long-running', 'oneshot'], 'kind')
    require(obj['readiness'] in (['completed'] if obj['kind'] == 'oneshot' else ['started', 'notified-ready']), 'readiness')
    req = obj['requires']
    require(isinstance(req, dict) and len(req) <= 64 and all(ident(k) and v in ['started', 'notified-ready', 'completed'] for k, v in req.items()), 'requires')
    for name, limit in [('after', 64), ('authority_requests', 16)]:
        values = obj[name]
        require(isinstance(values, list) and len(values) <= limit and all(ident(v) for v in values) and len(set(values)) == len(values), name)
    require(obj['id'] not in req and obj['id'] not in obj['after'], 'self-edge')
    retry = obj['restart']
    require(isinstance(retry, dict) and set(retry) == {'mode', 'retries', 'delay_ms'}, 'restart-fields')
    require(retry['mode'] in ['never', 'on-failure'], 'restart-mode')
    require(type(retry['retries']) is int and 0 <= retry['retries'] <= 16 and type(retry['delay_ms']) is int and 0 <= retry['delay_ms'] <= 60000, 'restart-bounds')
    require(retry['mode'] != 'never' or retry['retries'] == 0, 'never-retries')
    require(obj['kind'] != 'oneshot' or retry['mode'] == 'never', 'oneshot-retry')
    return obj


def graph(descriptors):
    require(0 < len(descriptors) <= 64, 'graph-size')
    nodes = {d['id']: d for d in descriptors}
    require(len(nodes) == len(descriptors), 'duplicate-service')
    edges = {}
    for name, d in nodes.items():
        edges[name] = set(d['requires']) | set(d['after'])
        require(edges[name] <= nodes.keys(), 'missing-provider')
        for provider, evidence in d['requires'].items():
            p = nodes[provider]
            supported = {'completed'} if p['kind'] == 'oneshot' else ({'started', 'notified-ready'} if p['readiness'] == 'notified-ready' else {'started'})
            require(evidence in supported, 'incompatible-evidence')
    done = set()
    while len(done) < len(nodes):
        ready = {n for n, deps in edges.items() if n not in done and deps <= done}
        require(bool(ready), 'ordering-cycle')
        done |= ready
    return True


def eligibility(evidence):
    fields = {'integrity', 'authenticity', 'freshness', 'target', 'authority'}
    require(set(evidence) == fields, 'eligibility-fields')
    require(all(type(v) is bool for v in evidence.values()), 'eligibility-types')
    return {'eligible': all(evidence.values()), 'failed': sorted(k for k, v in evidence.items() if not v)}


def summarize(samples):
    require(isinstance(samples, list) and bool(samples), 'no-samples')
    require(all(type(v) in [int, float] and math.isfinite(v) and v >= 0 for v in samples), 'invalid-sample')
    s = sorted(samples)
    n = len(s)
    median = s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
    return {'count': n, 'median': median, 'p95': s[math.ceil(.95 * n) - 1], 'max': s[-1], 'exploratory': n < 10}
