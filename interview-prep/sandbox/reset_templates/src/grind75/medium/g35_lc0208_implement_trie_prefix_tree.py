"""LeetCode 208. Build a structure that distinguishes full word matches from prefix matches.

Insert accepts lowercase words. Search requires an exact inserted word.
starts_with accepts any prefix of an inserted word, including the word itself.

Example 1:
Input:
    Operations: ["Trie", "insert", "search", "search", "starts_with", "insert", "search"]
    Arguments:  [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output:
    [null, null, true, false, true, null, true]

https://leetcode.com/problems/implement-trie-prefix-tree/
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
