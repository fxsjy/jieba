# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import jieba
import jieba.posseg as pseg


def test_cut_with_empty_dictionary(tmp_path):
    dict_path = tmp_path / "empty_dict.txt"
    dict_path.write_text("", encoding="utf-8")

    tok = jieba.Tokenizer(dictionary=str(dict_path))
    tok.tmp_dir = str(tmp_path)

    assert tok.lcut("测试文本") == ["测试", "文本"]
    assert tok.lcut("测试文本", HMM=False) == ["测", "试", "文", "本"]


def test_cut_and_suggest_freq_with_zero_total_dictionary(tmp_path):
    dict_path = tmp_path / "zero_dict.txt"
    dict_path.write_text("测试 0 n\n", encoding="utf-8")

    tok = jieba.Tokenizer(dictionary=str(dict_path))
    tok.tmp_dir = str(tmp_path)

    assert tok.lcut("测试", HMM=False) == ["测", "试"]
    assert tok.suggest_freq("测试", tune=False) == 1
    tok.add_word("测试")
    assert tok.lcut("测试", HMM=False) == ["测试"]


def test_posseg_with_empty_dictionary(tmp_path):
    dict_path = tmp_path / "empty_dict.txt"
    dict_path.write_text("", encoding="utf-8")

    tok = jieba.Tokenizer(dictionary=str(dict_path))
    tok.tmp_dir = str(tmp_path)
    ptok = pseg.POSTokenizer(tokenizer=tok)

    result = ptok.lcut("测试", HMM=False)
    assert [w.word for w in result] == ["测", "试"]
