# SPDX-License-Identifier: BSD-2-Clause
"""Fictional withdrawal and replacement decisions. Never run a build."""
from copy import deepcopy
import json
import unittest

import test_decision_draft as prior
from package_choices import identity
from withdrawal import assess, recovery


def pin(label):
    return prior.examples.sha(label.encode())


def receipt(name, start, end, inputs, parents=()):
    return dict(consumer=name, start=start, end=end, inputs=list(map(pin, inputs)),
                parents=list(map(pin, parents)))


class WithdrawalTests(unittest.TestCase):
    def setUp(self):
        self.history = {
            pin('before'): receipt('earlier', 60, 70, ['compiler']),
            pin('library'): receipt('library', 68, 75, ['lib', 'compiler']),
            pin('other'): receipt('other', 79, 82, ['compiler']),
            pin('after'): receipt('later', 80, 85, ['compiler']),
            pin('app'): receipt('app', 83, 85, ['tool'], ['library']),
            pin('image'): receipt('image', 88, 91, ['assembler'], ['app']),
        }
        self.event = dict(history=identity(self.history), trigger='tool-recall', subject=pin('compiler'),
                          start=70, end=80, withdrawn=95, generation=5,
                          prior=pin('previous-decision'), selection=pin('withdrawn-selection'),
                          evidence=pin('notice'))

    def report(self):
        original = deepcopy((self.event, self.history))
        result = assess(self.event, self.history)
        self.assertEqual((self.event, self.history), original)
        self.assertEqual(result['decision'], 'hold')
        self.assertEqual(result['event'], self.event)
        self.assertEqual(result['builds'], self.history)
        return result

    def test_tool_window_and_later_reuse(self):
        result = self.report()
        self.assertEqual(set(result['direct']), {pin('library'), pin('other')})
        self.assertEqual(result['consumers'], ['app', 'image', 'library', 'other'])
        self.assertEqual(result['unresolved'], [])
        self.history[pin('other')]['inputs'] = [pin('different-compiler')]
        self.assertNotIn('other', self.report()['consumers'])
        self.assertFalse(self.report()['complete'])

    def test_source_withdrawal_and_refresh(self):
        self.event.update(subject=pin('lib'), start=1, end=95)
        for trigger in ['advisory-refresh', 'evidence-change', 'decision-expiry', 'revocation']:
            self.event['trigger'] = trigger
            result = self.report()
            self.assertEqual(result['consumers'], ['app', 'image', 'library'])
            self.assertEqual(set(result['affected']), {pin(x) for x in ['library', 'app', 'image']})

    def test_omitted_output_or_hidden_edge(self):
        del self.history[pin('other')]
        self.assertFalse(self.report()['complete'])
        self.history[pin('app')]['parents'] = []
        self.history[pin('app')]['inputs'] = [pin('library')]
        self.event['history'] = identity(self.history)
        self.assertIn('image', self.report()['consumers'])
        self.assertFalse(self.report()['complete'])

    def test_missing_history(self):
        del self.history[pin('library')]
        result = self.report()
        self.assertEqual(set(result['unresolved']), {pin('app'), pin('image')})
        self.assertIn('other', result['consumers'])
        self.assertFalse(result['complete'])
        self.history = {}
        self.assertFalse(self.report()['complete'])

    def test_unknown_or_inconsistent_times(self):
        self.history[pin('library')]['start'] = None
        self.assertEqual(set(self.report()['unresolved']), {pin(x) for x in ['library', 'app', 'image']})
        self.history[pin('library')]['start'] = 68
        self.history[pin('library')]['parents'] = [pin('image')]
        self.assertFalse(self.report()['complete'])
        self.event['end'] = self.event['start']
        with self.assertRaises(ValueError):
            self.report()

    def replacement(self, refresh=True):
        # A different, independently reviewed selection uses the #10 example.
        self.example = prior.DecisionTests()
        self.addCleanup(self.example.doCleanups)
        self.example.setUp()
        if refresh:
            case = self.example.case
            manifest = json.loads((case.root / 'manifest.json').read_bytes())
            for name, entry in manifest['providers'].items():
                filename = name + '.json'
                feed = json.loads((case.root / filename).read_bytes())
                feed['published'] = 96
                entry.update(previous_published=90, previous_sha256=entry['sha256'],
                             sha256=case.write(filename, feed), retrieved=97)
            case.review['manifest_sha256'] = case.write('manifest.json', manifest)
            self.example.current['versions'] = self.example.snapshot()
            self.example.record['selection'] = deepcopy(self.example.current)
        self.report_data = self.report()
        self.example.state.update(generation=5, previous=identity(self.report_data), time_floor=99)
        self.example.record.update(generation=6, previous=identity(self.report_data))
        self.example.pin = identity(self.example.record)
        self.fresh = dict(generation=6, issued=101, expires=107,
                          review=self.example.pin, withdrawal=identity(self.report_data),
                          selection=identity(self.example.current))
        self.metadata_pin = identity(self.fresh)

    def check(self, match=False, now=102, floor=5):
        case = self.example
        result = recovery(self.report_data, self.fresh, self.metadata_pin, floor, now,
                          str(case.root), case.record, case.pin, case.current, case.state)
        self.assertEqual(result, dict(matches=match, decision='hold'))

    def test_delayed_client_and_reviewed_replacement(self):
        self.replacement()
        self.check(True)
        self.check(now=107)
        self.check(now=None)
        self.check(now=100)
        self.check(floor=6)
        self.check(floor=4)
        self.check(floor=True)
        self.fresh.update(generation=5)
        self.metadata_pin = identity(self.fresh)
        self.check()

    def test_replay_and_substitution(self):
        self.replacement()
        for key in ['selection', 'review', 'withdrawal']:
            old = self.fresh[key]
            self.fresh[key] = pin('other')
            self.metadata_pin = identity(self.fresh)
            self.check()
            self.fresh[key] = old
        self.metadata_pin = pin('substituted')
        self.check()
        self.metadata_pin = identity(self.fresh)
        self.report_data['event']['evidence'] = pin('forged')
        self.check()

    def test_missing_evidence_or_incomplete_trace(self):
        del self.history[pin('library')]
        self.replacement()
        self.check()
        self.history[pin('library')] = receipt('library', 68, 75, ['lib', 'compiler'])
        self.replacement()
        (self.example.root / 'osv.json').unlink()
        self.check()

    def test_recalled_input_cannot_return(self):
        self.event.update(trigger='revocation', subject=pin('lib'), start=1, end=95)
        self.replacement()
        self.check()

    def test_missing_replacement_leaf_or_old_snapshot(self):
        self.replacement(refresh=False)
        self.check()
        self.replacement()
        (self.example.root / 'objects' / pin('fixture compiler')).unlink()
        self.check()

    def test_review_cannot_substitute_other_bytes(self):
        self.replacement()
        case = self.example
        case.case.review['inputs']['lib']['sha256'] = pin('substitute')
        case.current['versions'] = case.snapshot()
        case.record['selection'] = deepcopy(case.current)
        case.pin = identity(case.record)
        self.fresh.update(review=case.pin, selection=identity(case.current))
        self.metadata_pin = identity(self.fresh)
        self.check()

    def test_same_selection_or_regressed_clock(self):
        self.replacement()
        self.example.state['time_floor'] = 103
        self.check()
        self.event['selection'] = identity(self.example.current)
        self.replacement()
        self.check()

    def test_report_is_a_snapshot(self):
        result = self.report()
        self.history[pin('before')]['inputs'].clear()
        self.event['trigger'] = 'evidence-change'
        self.assertEqual(result['builds'][pin('before')]['inputs'], [pin('compiler')])
        self.assertEqual(result['event']['trigger'], 'tool-recall')
        self.assertEqual(identity(result['builds']), result['event']['history'])

    def test_limits_and_unknowns(self):
        self.event['subject'] = pin('unobserved')
        self.assertFalse(self.report()['complete'])
        self.history[pin('other')]['inputs'] = [pin(str(i)) for i in range(33)]
        with self.assertRaises(ValueError):
            self.report()
        self.history = {pin(str(i)): receipt('consumer', 70, 71, ['compiler']) for i in range(65)}
        with self.assertRaises(ValueError):
            self.report()

    def test_review_must_follow_withdrawal(self):
        self.event['withdrawn'] = 100
        self.replacement()
        self.check()


if __name__ == '__main__':
    unittest.main()
