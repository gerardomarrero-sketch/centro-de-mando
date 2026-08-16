from wordcount import count_words


def test_counts_simple_sentence():
    assert count_words("hola mundo") == 2


def test_ignores_extra_whitespace():
    assert count_words("hola   mundo\ncomo estas") == 4


def test_empty_string_has_zero_words():
    assert count_words("") == 0
