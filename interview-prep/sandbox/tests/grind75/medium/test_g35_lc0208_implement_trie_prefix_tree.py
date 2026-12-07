import pytest

from grind75.medium.g35_lc0208_implement_trie_prefix_tree import Trie


def test_shared_prefixes():
    trie = Trie()
    assert not trie.search("app")
    assert not trie.starts_with("app")
    trie.insert("apple")
    trie.insert("apply")
    trie.insert("apple")
    assert trie.search("apple")
    assert trie.search("apply")
    assert not trie.search("app")
    assert not trie.starts_with("aq")
    assert trie.starts_with("app")
    trie.insert("app")
    trie.insert("apt")
    assert trie.search("app")
    assert trie.search("apt")
    assert not Trie().search("app")
