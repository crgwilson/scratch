"""Implement a trie for lowercase words.

insert records a word and is idempotent. search matches whole words.
starts_with matches prefixes of inserted words. The empty string is a valid
word: search("") is true only after inserting it, and starts_with("") is
true once any word has been inserted. Operations take O(len(text)) time.

Example: insert("apple"), search("app") -> False, starts_with("app") -> True.
"""


class Trie:
    def __init__(self) -> None:
        raise NotImplementedError

    def insert(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def starts_with(self, prefix: str) -> bool:
        raise NotImplementedError
