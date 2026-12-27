# SPDX-License-Identifier: BSD-2-Clause
"""Synthetic #55 examples only. Inputs stand for independently verified facts."""
import unittest


# Fixed enrolled device. The interval must meet the later floor/issue
# time (10) and precede the earliest expiry (20). None means untrusted.
OLD, NEXT, OTHER = (7, 'old'), (8, 'chosen'), (8, 'conflict')
VALID = (True, True, (10, 19))


def ready(anchor, boot, interval):
    return anchor and boot and interval is not None and 10 <= interval[0] <= interval[1] < 20


def resume(reservation, live, disk, platform=VALID, fenced=True):
    # One intact prepared intent OLD -> NEXT. Fencing includes draining I/O.
    if not ready(*platform) or not fenced:
        return 'stop'
    if reservation is None and live == disk == OLD:
        return 'defer'
    if reservation != NEXT:
        return 'stop'
    if live == disk == OLD:
        return 'extend'
    if live == NEXT and disk == OLD:
        return 'publish'
    if live == disk == NEXT:
        return 'reconcile'
    return 'stop'


def finish(live, disk, confirmed, platform=VALID):
    # Final readback for the same enrolled operation, after publication.
    if not ready(*platform) or live != NEXT or disk != NEXT:
        return 'stop'
    if confirmed is None:
        return 'pending'
    return 'clear intent' if confirmed == NEXT else 'stop'


def repair(confirmed, signers, incident='fresh', platform=VALID):
    # Checkpoint names NEXT. Only a, b and c are independent custodians.
    if not ready(*platform) or confirmed != NEXT or incident != 'fresh':
        return 'stop'
    return 'reserve' if len({'a', 'b', 'c'}.intersection(signers)) >= 2 else 'stop'


class RecoveryExamples(unittest.TestCase):
    def test_platform_and_interval(self):
        self.assertTrue(ready(True, True, (10, 19)))
        for facts in [(False, True, (10, 19)), (True, False, (10, 19)),
                      (True, True, None), (True, True, (9, 11)),
                      (True, True, (12, 11)), (True, True, (11, 20))]:
            self.assertFalse(ready(*facts))
            self.assertEqual(resume(NEXT, OLD, OLD, facts), 'stop')
            self.assertEqual(repair(NEXT, ('a', 'b'), platform=facts), 'stop')

    def test_interrupted_advance(self):
        self.assertEqual(resume(NEXT, OLD, OLD, fenced=False), 'stop')
        # Independent reservation, live commitment and published record.
        for facts, expected in [
                ((None, OLD, OLD), 'defer'),
                ((OTHER, OLD, OLD), 'stop'),
                ((NEXT, OLD, OLD), 'extend'),
                ((NEXT, None, OLD), 'stop'),
                ((NEXT, OLD, NEXT), 'stop'),
                ((NEXT, NEXT, OLD), 'publish'),
                ((NEXT, NEXT, NEXT), 'reconcile'),
                ((NEXT, OTHER, OLD), 'stop'),
                ((NEXT, NEXT, OTHER), 'stop'),
                ((None, NEXT, OLD), 'stop')]:
            self.assertEqual(resume(*facts), expected, facts)

    def test_confirmation(self):
        self.assertEqual(finish(NEXT, NEXT, None), 'pending')
        self.assertEqual(finish(NEXT, NEXT, NEXT), 'clear intent')
        self.assertEqual(finish(NEXT, NEXT, OTHER), 'stop')
        self.assertEqual(finish(NEXT, OLD, NEXT), 'stop')
        self.assertEqual(finish(OLD, NEXT, NEXT), 'stop')
        self.assertEqual(finish(NEXT, NEXT, NEXT, (True, True, (19, 20))), 'stop')

    def test_replacement(self):
        self.assertEqual(repair(NEXT, ('a', 'c')), 'reserve')
        self.assertEqual(repair(NEXT, ('a', 'b', 'c')), 'reserve')
        for signers in [('a', 'a'), ('a', 'publisher'), ()]:
            self.assertEqual(repair(NEXT, signers), 'stop')
        for history in [None, OLD, OTHER]:
            self.assertEqual(repair(history, ('a', 'b')), 'stop')
        for incident in ['pending', 'consumed', 'unknown']:
            self.assertEqual(repair(NEXT, ('a', 'b'), incident), 'stop')


if __name__ == '__main__':
    unittest.main()
