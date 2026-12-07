from data_structures.trie import Trie


def test_exact_words_prefixes_and_shared_branches():
    trie = Trie()
    assert not trie.search("apple")
    assert not trie.starts_with("app")
    trie.insert("apple")
    trie.insert("apply")
    trie.insert("apt")
    assert trie.starts_with("app")
    assert trie.starts_with("apt")
    assert not trie.starts_with("apq")
    assert not trie.search("app")
    trie.insert("app")
    trie.insert("app")
    for word in ["app", "apple", "apply", "apt"]:
        assert trie.search(word)
    assert not trie.search("apples")
    assert not Trie().starts_with("ap")


def test_empty_word_and_prefix():
    trie = Trie()
    assert not trie.starts_with("")
    assert not trie.search("")
    trie.insert("cat")
    assert trie.starts_with("")
    assert not trie.search("")
    trie.insert("")
    assert trie.search("")
    assert trie.search("cat")
