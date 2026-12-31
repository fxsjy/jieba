# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import unittest

from jieba.analyse.textrank import TextRank
from jieba.posseg import pair


class Tokenizer(object):
    def cut(self, tokens):
        return iter(tokens)


class TestTextRank(unittest.TestCase):
    def setUp(self):
        self.rank = TextRank()
        self.rank.tokenizer = Tokenizer()
        self.rank.span = 3

    def test_filtered_tokens_take_up_space_and_tail_pairs_are_used(self):
        tokens = [pair("北京", "ns"), pair("和", "c"), pair("的", "uj"),
                  pair("上海", "ns"), pair("与", "c"), pair("广州", "ns")]
        tags = self.rank.textrank(tokens, topK=None)
        self.assertEqual(set(tags), {"上海", "广州"})
        flagged = self.rank.textrank(tokens, topK=None, withFlag=True)
        self.assertEqual(set(flagged), {tokens[3], tokens[5]})

    def test_each_token_is_filtered_once(self):
        tokens = [pair("北京", "ns"), pair("上海", "ns"), pair("和", "c"),
                  pair("深圳", "ns"), pair("广州", "ns")]
        seen = []
        accept = self.rank.pairfilter

        def record(token):
            seen.append(token)
            return accept(token)

        self.rank.pairfilter = record
        self.rank.textrank(iter(tokens))
        self.assertEqual(seen, tokens)


if __name__ == "__main__":
    unittest.main()
