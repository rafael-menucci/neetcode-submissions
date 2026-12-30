"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if node is None:
            return None

        copies: dict[Optional['Node'], Optional['Node']] = {}
    
        def dfs(node: 'Node') -> 'Node':
            if node in copies:
                return copies[node]

            copied_node = Node(val=node.val)
            copies[node] = copied_node
            new_neighbors = []
            for neighbor in node.neighbors:
                new_neighbor = dfs(neighbor)
                new_neighbors.append(new_neighbor)
            copied_node.neighbors = new_neighbors
            return copied_node

        return dfs(node)