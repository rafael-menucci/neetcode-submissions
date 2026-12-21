class ListNode:
    def __init__(
        self,
        key: int = 0,
        val: int = 0,
        prev: Optional["ListNode"] = None,
        next: Optional["ListNode"] = None,
    ) -> None:
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache:
    def __init__(self, capacity: int):
        self._capacity = capacity
        self._cache: dict[int, ListNode] = {}
        self._left = ListNode()
        self._right = ListNode()
        self._left.next = self._right
        self._right.prev = self._left

    def get(self, key: int) -> int:
        node = self._cache.get(key)
        if node is None:
            return -1
        self._remove(node)
        self._insert_at_end(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self._cache:
            self._remove(self._cache[key])
        node = ListNode(key, value)
        self._cache[key] = node
        self._insert_at_end(node)

        if len(self._cache) > self._capacity:
            least_recent = self._left.next
            assert least_recent is not None
            self._remove(least_recent)
            del self._cache[least_recent.key]

    def _remove(self, node: ListNode) -> None:
        before, after = node.prev, node.next
        assert before is not None and after is not None
        before.next = after
        after.prev = before

    def _insert_at_end(self, node: ListNode) -> None:
        last = self._right.prev
        assert last is not None
        last.next = node
        node.prev = last
        node.next = self._right
        self._right.prev = node

        
