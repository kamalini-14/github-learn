"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return root
        from collections import deque
        q=deque([root])
        while q:
            ak=len(q)
            for _ in range(ak):
                k=q.popleft()
                ak-=1
                if ak==0:
                    k.next=None
                else:
                    a=q[0]
                    k.next=a
                if k.left:
                    q.append(k.left)
                if k.right:
                    q.append(k.right)
        return root