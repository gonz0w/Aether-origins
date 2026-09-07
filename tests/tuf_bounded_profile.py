#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Test-only conservative top-level TUF profile; no production eligibility API."""
import re
from pathlib import Path
from datetime import datetime, timezone, timedelta

from tuf.api.metadata import Metadata
from tuf.ngclient import Updater
from tuf.ngclient.config import UpdaterConfig


class ProfileRejected(Exception):
    """Named profile precondition, distinct from upstream trust failures."""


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
    client = Updater(str(cache), 'https://fixture.invalid/metadata/',
                     target_dir=str(targets),
                     target_base_url='https://fixture.invalid/targets/',
                     bootstrap=bootstrap, fetcher=fetcher,
                     config=UpdaterConfig(max_root_rotations=root_budget,
                         max_delegations=0, root_max_length=limit,
                         targets_max_length=limit))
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
    if info.length > 16777216:
        raise ProfileRejected('PROFILE-TARGET-LIMIT')
    if not re.fullmatch('[0-9a-f]{64}', info.hashes.get('sha256', '')):
        raise ProfileRejected('PROFILE-TARGET-SHA256-REQUIRED')
    # The caller receives upstream's verified private target path, not a
    # production authorization receipt or unbounded in-memory payload.
    result = Path(client.download_target(info))
    check_time(time_window, previous_time_floor)
    return result
