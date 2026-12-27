#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Test-only conservative top-level TUF profile; no production eligibility API."""
import re
from pathlib import Path
from datetime import datetime, timezone, timedelta

from tuf.api.metadata import Metadata
from tuf.ngclient import Updater
from tuf.ngclient.config import UpdaterConfig


MAX_TARGET_BYTES = 1 << 30


class ProfileRejected(Exception):
    """Named profile precondition, distinct from upstream trust failures."""


class TransferBudget:
    """One offline Updater session. Charge maxima before calling the fixture."""
    def __init__(self, source):
        self.source = source
        self.requests = set()
        self.roots = 0
        self.reserved = 0
        self.target_requested = False

    def download_bytes(self, url, max_length):
        match = re.fullmatch(
            r'https://fixture\.invalid/metadata/(timestamp|[1-9][0-9]*\.(root|snapshot|targets))\.json',
            url)
        if not match:
            raise ProfileRejected('PROFILE-CONSISTENT-ROLE')
        role = match[2] or 'timestamp'
        limit = 16384 if role == 'timestamp' else 1 << 20
        if type(max_length) is not int or not 0 < max_length <= limit:
            raise ProfileRejected('PROFILE-ROLE-LIMIT')
        if (self.target_requested or url in self.requests or len(self.requests) >= 7
                or (role == 'root' and self.roots >= 4)):
            raise ProfileRejected('PROFILE-REQUEST-LIMIT')
        if self.reserved + max_length > 6 << 20:
            raise ProfileRejected('PROFILE-METADATA-TOTAL')
        self.requests.add(url)
        self.roots += int(role == 'root')
        self.reserved += max_length
        return self.source.download_bytes(url, max_length)

    def download_file(self, url, max_length):
        if (self.target_requested or type(max_length) is not int
                or not 0 <= max_length <= MAX_TARGET_BYTES
                or not re.fullmatch(r'https://fixture\.invalid/targets/[0-9a-f]{64}\.fixture\.txt', url)):
            raise ProfileRejected('PROFILE-TARGET-REQUEST')
        self.target_requested = True
        return self.source.download_file(url, max_length)


def download_reference(bootstrap, cache, targets, source, name, *, time_window,
                       previous_time_floor):
    """Selected reference. Each invocation needs new, private staging."""
    if name != 'fixture.txt' or any(Path(cache).iterdir()) or any(Path(targets).iterdir()):
        raise ProfileRejected('PROFILE-STAGING')
    if len(bootstrap) > 1 << 20:
        raise ProfileRejected('PROFILE-METADATA-LIMIT')
    if not Metadata.from_bytes(bootstrap).signed.consistent_snapshot:
        raise ProfileRejected('PROFILE-CONSISTENT-ROOT')
    return download_top_level(bootstrap, cache, targets, TransferBudget(source), name,
                              root_budget=4, time_window=time_window,
                              previous_time_floor=previous_time_floor)


def read_metadata(path, limit):
    with Path(path).open('rb') as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ProfileRejected('PROFILE-METADATA-LIMIT')
    return Metadata.from_bytes(data)


def now_utc():
    return datetime.now(timezone.utc)


def check_time(window, floor):
    if window is None or floor is None:
        raise ProfileRejected('PROFILE-TIME-UNKNOWN')
    if type(window) is not tuple or len(window) != 2:
        raise ProfileRejected('PROFILE-TIME-INVALID')
    if any(not isinstance(value, datetime) or value.utcoffset() != timedelta(0)
           for value in (*window, floor)):
        raise ProfileRejected('PROFILE-TIME-INVALID')
    lower, upper = window
    if lower > upper:
        raise ProfileRejected('PROFILE-TIME-INVALID')
    if lower < floor:
        raise ProfileRejected('PROFILE-TIME-REGRESSION')
    if not lower <= now_utc() <= upper:
        raise ProfileRejected('PROFILE-TIME-OUTSIDE-WINDOW')


def download_top_level(bootstrap, cache, targets, fetcher, name, root_budget=2,
                       *, time_window=None, previous_time_floor=None):
    # This fixture assumes a stable, private owner-controlled cache. Updater
    # verifies and persists the metadata before these public API observations.
    if type(root_budget) is not int or not 1 <= root_budget <= 32:
        raise ProfileRejected('PROFILE-ROOT-BUDGET-INVALID')
    check_time(time_window, previous_time_floor)
    limit = 1024 * 1024
    if len(bootstrap) > limit:
        raise ProfileRejected('PROFILE-METADATA-LIMIT')
    initial = Metadata.from_bytes(bootstrap).signed.version
    reference = isinstance(fetcher, TransferBudget)
    caps = dict(timestamp_max_length=16384, snapshot_max_length=limit) if reference else {}
    client = Updater(str(cache), 'https://fixture.invalid/metadata/',
                     target_dir=str(targets),
                     target_base_url='https://fixture.invalid/targets/',
                     bootstrap=bootstrap, fetcher=fetcher,
                     config=UpdaterConfig(max_root_rotations=root_budget,
                         max_delegations=0, root_max_length=limit,
                         targets_max_length=limit, **caps))
    client.refresh()
    current = read_metadata(Path(cache) / 'root.json', limit).signed.version
    if current - initial >= root_budget:
        raise ProfileRejected('PROFILE-ROOT-BUDGET-REACHED')
    metadata = read_metadata(Path(cache) / 'targets.json', limit)
    if metadata.signed.delegations is not None:
        raise ProfileRejected('PROFILE-DELEGATIONS-UNSUPPORTED')
    for role in ('root', 'timestamp', 'snapshot', 'targets'):
        authenticated = read_metadata(Path(cache) / (role + '.json'), limit)
        if time_window[1] >= authenticated.signed.expires:
            raise ProfileRejected('PROFILE-TIME-EXPIRY')
    check_time(time_window, previous_time_floor)
    info = client.get_targetinfo(name)
    if info is None:
        raise ProfileRejected('PROFILE-TARGET-ABSENT')
    if type(info.length) is not int or not 0 <= info.length <= MAX_TARGET_BYTES:
        raise ProfileRejected('PROFILE-TARGET-LIMIT')
    if not re.fullmatch('[0-9a-f]{64}', info.hashes.get('sha256', '')):
        raise ProfileRejected('PROFILE-TARGET-SHA256-REQUIRED')
    # The caller receives upstream's verified private target path, not a
    # production authorization receipt or unbounded in-memory payload.
    result = Path(client.download_target(info))
    check_time(time_window, previous_time_floor)
    return result
