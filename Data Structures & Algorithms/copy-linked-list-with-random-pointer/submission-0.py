"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        map_: dict[Node, Node] = {}

        curr = head
        while curr:
            new_node = Node(x=curr.val)
            map_[curr] = new_node
            curr = curr.next

        curr = head
        while curr:
            new_curr = map_[curr]
            new_next = map_.get(curr.next)  # type: ignore
            new_random = map_.get(curr.random)  # type: ignore
            new_curr.next = new_next
            new_curr.random = new_random
            curr = curr.next

        return map_.get(head)