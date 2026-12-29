# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import unittest

from jieba import finalseg


class ViterbiTest(unittest.TestCase):
    def test_traceback(self):
        for text, expected in [('中', 'S'), ('北京', 'BE'), ('南京市长江大桥', 'BMEBMME')]:
            prob, path = finalseg.viterbi(
                text, 'BMES', finalseg.start_P, finalseg.trans_P, finalseg.emit_P)
            self.assertEqual(path, list(expected))
            score = finalseg.start_P[path[0]] + finalseg.emit_P[path[0]][text[0]]
            for i in range(1, len(text)):
                score += finalseg.trans_P[path[i - 1]][path[i]]
                score += finalseg.emit_P[path[i]][text[i]]
            self.assertEqual(prob, score)

    def test_tied_paths(self):
        states = 'BMES'
        start = dict.fromkeys(states, 0.0)
        trans = dict.fromkeys(states, start)
        emit = dict.fromkeys(states, {'字': 0.0})
        self.assertEqual(finalseg.viterbi('字字字', states, start, trans, emit),
                         (0.0, list('SSS')))


if __name__ == '__main__':
    unittest.main()
