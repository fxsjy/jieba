# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import unittest

from jieba.analyse import TextRank


class TestSingleKeyword(unittest.TestCase):
    def setUp(self):
        self.rank = TextRank()

    def test_single_keyword(self):
        self.assertEqual(self.rank.textrank('教育'), ['教育'])
        self.assertEqual(self.rank.extract_tags('教育！', withWeight=True),
                         [('教育', 1.0)])

    def test_preserve_pos_and_weight(self):
        word, = self.rank.tokenizer.cut('教育')
        self.assertEqual(self.rank.textrank('教育', withFlag=True), [word])
        self.assertEqual(self.rank.textrank('教育', withFlag=True,
                                            withWeight=True, topK=None),
                         [(word, 1.0)])

    def test_filters_still_apply(self):
        self.assertEqual(self.rank.textrank(''), [])
        self.assertEqual(self.rank.textrank('我'), [])
        self.assertEqual(self.rank.textrank('教育', allowPOS=('ns',)), [])
        self.rank.stop_words.add('教育')
        self.assertEqual(self.rank.textrank('教育'), [])

    def test_multiple_keywords(self):
        text = '教育 科技'
        self.assertEqual(set(self.rank.textrank(text)), {'教育', '科技'})
        self.assertEqual(self.rank.textrank(text, topK=1),
                         self.rank.textrank(text)[:1])
        self.rank.span = 1
        self.assertEqual(self.rank.textrank(text), [])


if __name__ == '__main__':
    unittest.main()
