"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited = {}
        visited[node] = Node(node.val)
        q = [node]
        while q:
            curr = q.pop()
            for nod in curr.neighbors:
                if nod not in visited:
                    visited[nod] = Node(nod.val)
                    q.append(nod)
                visited[curr].neighbors.append(visited[nod])
        return visited[node]