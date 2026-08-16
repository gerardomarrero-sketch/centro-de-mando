from wordcount import count_words


def test_counts_simple_sentence():
    assert count_words("hola mundo") == 2


def test_ignores_extra_whitespace():
    assert count_words("hola   mundo\ncomo estas") == 4
