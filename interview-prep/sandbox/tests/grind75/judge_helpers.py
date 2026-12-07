from collections import deque

from grind75.judge_types import ListNode, TreeNode


def linked(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def list_values(head):
    values = []
    seen = set()
    while head is not None:
        assert id(head) not in seen, "Unexpected linked list cycle"
        seen.add(id(head))
        values.append(head.val)
        head = head.next
    return values


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    parents = deque([root])
    remaining = iter(values[1:])
    for left in remaining:
        parent = parents.popleft()
        right = next(remaining, None)
        if left is not None:
            parent.left = TreeNode(left)
            parents.append(parent.left)
        if right is not None:
            parent.right = TreeNode(right)
            parents.append(parent.right)
    return root


def tree_values(root):
    values = []
    pending = deque([root])
    seen = set()
    while pending:
        node = pending.popleft()
        if node is None:
            values.append(None)
            continue
        assert id(node) not in seen, "Expected a tree without shared nodes or cycles"
        seen.add(id(node))
        values.append(node.val)
        pending.extend((node.left, node.right))
    while values and values[-1] is None:
        values.pop()
    return values


class LimitedReads(list):
    """Count inspected entries, including entries reached through iteration."""
    def __init__(self, values, budget):
        super().__init__(values)
        self.remaining = budget

    def _read(self, count):
        self.remaining -= count
        assert self.remaining >= 0, "Too many reads for logarithmic search"

    def __getitem__(self, index):
        if isinstance(index, slice):
            self._read(len(range(*index.indices(len(self)))))
        else:
            self._read(1)
        return super().__getitem__(index)

    def __iter__(self):
        for index in range(len(self)):
            yield self[index]

    def index(self, value, start=0, stop=None):
        for index in range(*slice(start, stop).indices(len(self))):
            if self[index] == value:
                return index
        raise ValueError(f"{value!r} is not in the list")
