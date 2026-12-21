"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        map_ = defaultdict(lambda: Node(0))
        map_[None] = None
        curr = head

        while curr:
            map_[curr].val = curr.val
            map_[curr].next = map_[curr.next]
            map_[curr].random = map_[curr.random]
            curr = curr.next

        return map_.get(head)