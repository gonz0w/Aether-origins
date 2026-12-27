# SPDX-License-Identifier: BSD-2-Clause
"""Inspect the fixed wc recipe and validated Toybox source plan without writing it."""
import hashlib
from pathlib import Path

import package_choices as choices
import research_intake as intake

RECIPE = Path(__file__).resolve().parents[1] / 'packages/base/wc/0.8.14'
RECIPE_PINS = {
    'miniconfig': '9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac',
    'package.mk.in': 'ab2a28f55544f65b59f8017b7dbb4fd29c38b3f560c45ecc0e8062e84fef0988',
    'phases.sh.in': '7f4523be6e5b7b7fd7e53dc3cd2c2ca20081b84d1c2d3068173bab4e95e85485',
    'source.kv': 'b40a31adbd58ab5de30839e68f690c7b7ca31c98aa388adcaf77ef8beb5c7d5c',
}
# Public Toybox 0.8.14 archive members used by the recipe and its generators.
MEMBERS = {
    'Config.in': '950f7aa4c5910f5dc602ce491829d1845f3234f8f067a77c4505bf2323d40862',
    'LICENSE': '948039f91e7e23916019047a035c69214447323c5fc272aefc0fd21e505bf41d',
    'lib/toyflags.h': 'bda01cab378883850cf6cf030aee43a3f46096643bca406cb102c2489c25610e',
    'main.c': 'fadb39573d30456b66639e9d374e604dd27e34665af98560114c1850b1b2d725',
    'scripts/genconfig.sh': '2335420d8c5fd368eca5c1b44a9747aa1eb7ed94978474ab207741b7e8486440',
    'scripts/kconfig.c': '72cd69c3b142eb4a3daf8bc368f441ceda81302a15199f5a32998858d319a98e',
    'scripts/make.sh': 'a56f72e811ae89fe90e465c71d20a20bcc225c48b3f62c5c8b289131e0900b38',
    'scripts/mkflags.c': '2cffd7fd4ac90b96a1846c8be6c99674d4475250e8878bf138a629e868d0e8b4',
    'scripts/portability.sh': '91b4b7cf085878651b93a0305a5d870a734178b2f594dfb0012bf95c0df7b74a',
    'tests/wc.test': '2fb45e5b72ecb052e5ce14629e406a44ba0a452abb2e1fbe82589c0ed7592978',
    'toys.h': '1d52d76d0c2d2f324e6f4ed1fe03eb4ead0bd64823639a8d2cb814689f06c822',
    'toys/posix/wc.c': '7a29091f52c07f9cbd8cfbb2e836c611558f87783f5dea73ccd1a59ac0bdec9a',
}


def fact(path, data):
    return dict(path=path, size=len(data), sha256=hashlib.sha256(data).hexdigest())


def check(archive):
    recipe = [fact(name, choices.read(RECIPE / name, 8192, pin))
              for name, pin in sorted(RECIPE_PINS.items())]
    compressed = intake.read_archive(archive, intake.TOYBOX)
    entries, _ = intake.archive_plan(compressed, intake.TOYBOX)
    files = {'/'.join(parts): data for parts, data, _, directory in entries if not directory}
    members = []
    for name, pin in sorted(MEMBERS.items()):
        data = files.get(name)
        intake.require(data is not None and hashlib.sha256(data).hexdigest() == pin,
                       'Required source member missing or changed: ' + name)
        members.append(fact(name, data))
    return dict(schema='origins-wc-source-preflight-v1', status='source-preflight-only',
                archive=dict(root=intake.TOYBOX.root, size=intake.TOYBOX.size,
                             sha256=intake.TOYBOX.digest),
                recipe=recipe, members=members,
                owner_extraction=dict(archive_root=intake.TOYBOX.root, destination='WRKDIR/source'),
                source_authority='not-enrolled', sdk='unbound')
