"""Exercise the simple text protocol without a game server."""
from pathlib import Path
import subprocess
import sys
import unittest

BOT = Path(sys.argv.pop(1)).resolve()
MARKER = '>>>BOTZONE_REQUEST_KEEP_RUNNING<<<'


def replay(hand, *events):
    requests = ['1', '0 0 0', '1 0 0 0 0 ' + hand, *events]
    result = subprocess.run([BOT], input='\n'.join(requests) + '\n',
                            capture_output=True, text=True, timeout=10, check=True)
    lines = result.stdout.splitlines()
    assert lines[1::2] == [MARKER] * (2 + len(events)), lines[:12]
    assert len(lines) == 2 * (2 + len(events)), lines[:12]
    assert lines[0:4:2] == ['PASS', 'PASS']
    return lines[4::2]


class Replay(unittest.TestCase):
    def test_draw_and_discard(self):
        hand = 'W1 W4 W7 W9 T1 T4 T7 T9 B1 B4 B7 F1 J1'
        response, = replay(hand, '2 B9')
        action, tile = response.split()
        self.assertEqual(action, 'PLAY')
        self.assertIn(tile, hand.split() + ['B9'])

    def test_concealed_kong_has_no_extra_discard(self):
        hand = 'W1 W1 W1 W9 T1 T4 T7 T9 B1 B4 B7 F1 J1'
        self.assertEqual(replay(hand, '2 W1'), ['GANG W1'])

    def test_seven_pairs_candidates(self):
        # Three triplets leave only one single. Two triplets leave exactly two.
        for hand in ('J1 J1 W1 W1 W1 T2 T2 T2 B5 B5 B5 F2 F2',
                     'J1 J1 W1 W1 W1 T2 T2 T2 B5 B5 F2 F2 W7'):
            with self.subTest(hand=hand):
                response, = replay(hand, '2 B9')
                action, tile = response.split()
                self.assertEqual(action, 'PLAY')
                self.assertIn(tile, hand.split() + ['B9'])

    def test_winning_draw(self):
        hand = 'W1 W1 W2 W2 W3 W3 W4 W4 W5 W5 W6 W6 W7'
        self.assertEqual(replay(hand, '2 W7'), ['HU'])

    def test_opponent_draw(self):
        hand = 'W1 W4 W7 W9 T1 T4 T7 T9 B1 B4 B7 F1 J1'
        self.assertEqual(replay(hand, '3 1 DRAW'), ['PASS'])


if __name__ == '__main__':
    unittest.main()
