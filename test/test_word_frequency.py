# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from io import BytesIO
import unittest

import jieba


class TestWordFrequency(unittest.TestCase):
    def setUp(self):
        self.tk = jieba.Tokenizer()
        data = '山 6\n水 6\n山水 1\n星光 15\n'.encode('utf-8')
        self.tk.FREQ, self.tk.total = self.tk.gen_pfdict(BytesIO(data))
        self.tk.initialized = True

    def test_replace_and_insert(self):
        for word, freq in [('星光', 20), ('星光', 4), ('星', 3), ('海洋', 7)]:
            self.tk.add_word(word, freq)
            self.assertEqual(self.tk.FREQ[word], freq)
            self.assertEqual(self.tk.total, sum(self.tk.FREQ.values()))

    def test_reloading_userdict_preserves_segmentation(self):
        data = '星光 16 n\n'.encode('utf-8')
        for _ in range(2):
            self.tk.load_userdict(BytesIO(data))
            self.assertEqual(self.tk.lcut('山水', HMM=False), ['山', '水'])
            self.assertEqual(self.tk.total, 29)

    def test_delete_and_repopulate(self):
        tk = jieba.Tokenizer()
        tk.initialized = True
        word = '测试词条'
        forced = jieba.finalseg.Force_Split_Words
        if word not in forced:
            self.addCleanup(forced.discard, word)
        tk.add_word(word, 7)
        tk.del_word(word)
        self.assertEqual(tk.total, 0)
        self.assertEqual(tk.lcut('山水', HMM=False), ['山', '水'])
        tk.add_word('山水')
        self.assertEqual(tk.total, tk.FREQ['山水'])
        self.assertGreater(tk.total, 0)


if __name__ == '__main__':
    unittest.main()
