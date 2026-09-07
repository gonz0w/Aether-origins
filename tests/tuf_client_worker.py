#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Test-only child for ordinary process restart against private fixture data."""
import json
import os
import signal
from pathlib import Path
import sys

from test_tuf_fixture import MemoryFetcher, Updater, exceptions


def main():
    # Input paths and public repository bytes are produced by the owning test.
    # This helper is not a general untrusted metadata or admission entry point.
    data = json.loads(Path(sys.argv[1]).read_text())
    phase = data.get('interrupt_timestamp')
    if phase is not None:
        if phase not in ('before', 'after'):
            raise ValueError('Invalid test interruption phase')
        original_replace = os.replace

        def replace(source, destination):
            if Path(destination) == Path(data['cache']) / 'timestamp.json':
                if phase == 'after':
                    original_replace(source, destination)
                print('TIMESTAMP-' + phase, file=sys.stderr, flush=True)
                os.kill(os.getpid(), signal.SIGKILL)
            return original_replace(source, destination)

        os.replace = replace
    client = Updater(data['cache'], 'https://fixture.invalid/metadata/',
                     target_dir=data['targets'],
                     target_base_url='https://fixture.invalid/targets/',
                     bootstrap=bytes.fromhex(data['bootstrap']),
                     fetcher=MemoryFetcher({k:bytes.fromhex(v)
                                            for k, v in data['files'].items()}))
    try:
        client.refresh()
        info = client.get_targetinfo('fixture.txt')
        if info is None:
            raise RuntimeError('Positive target missing')
        print(Path(client.download_target(info)).read_bytes().hex())
    except exceptions.BadVersionNumberError:
        print('BadVersionNumberError', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
