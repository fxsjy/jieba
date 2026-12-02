# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import jieba
import jieba.posseg as pseg


def test_add_word_with_brackets_and_emoticons(tmp_path):
    tok = jieba.Tokenizer()
    tok.tmp_dir = str(tmp_path)
    for w in ["[捂脸]", "[doge]", "___捂脸___", "___doge___"]:
        tok.add_word(w, freq=10000, tag="nz")

    tokens = tok.lcut("[捂脸][doge]哈哈哈___捂脸___和___doge___")
    assert tokens == ["[捂脸]", "[doge]", "哈哈哈", "___捂脸___", "和", "___doge___"]
    assert tok.lcut("[捂脸][doge]", HMM=False) == ["[捂脸]", "[doge]"]
    assert tok.lcut("[捂脸][doge]", cut_all=True) == ["[捂脸]", "[doge]"]


def test_posseg_with_brackets_user_word(tmp_path):
    tok = jieba.Tokenizer()
    tok.tmp_dir = str(tmp_path)
    ptok = pseg.POSTokenizer(tokenizer=tok)
    for w in ["[捂脸]", "[doge]", "Link-port4-5"]:
        tok.add_word(w, freq=10000, tag="nz")

    pairs = [(w.word, w.flag) for w in ptok.lcut("[捂脸][doge]Link-port4-5")]
    assert pairs == [("[捂脸]", "nz"), ("[doge]", "nz"), ("Link-port4-5", "nz")]


def test_add_word_and_suggest_freq_with_brackets_mixed_identifier(tmp_path):
    tok = jieba.Tokenizer()
    tok.tmp_dir = str(tmp_path)
    term = "IU_Query_Test_Port_[Link_port4-5]"
    tok.add_word(term)
    tok.suggest_freq(term, tune=True)

    text = "IU_Query_Test_Port_[Link_port4-5]  FAIL  Down"
    assert tok.lcut(text) == [term, " ", " ", "FAIL", " ", " ", "Down"]


def test_load_userdict_and_del_word_non_han(tmp_path):
    userdict = tmp_path / "userdict_punct.txt"
    userdict.write_text("[开心] 10000 nz\nPort(4-5)\n", encoding="utf-8")

    tok = jieba.Tokenizer()
    tok.tmp_dir = str(tmp_path)
    with open(str(userdict), "rb") as f:
        tok.load_userdict(f)

    assert tok.lcut("测试[开心]Port(4-5)结果") == [
        "测试", "[开心]", "Port(4-5)", "结果"
    ]

    tok.del_word("[开心]")
    assert tok.lcut("[开心]") == ["[", "开心", "]"]
