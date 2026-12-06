# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        from collections import deque
        q=deque([root])
        r=[]
        ak=-1
        while q:
            c=[]
            ak+=1
            for i in range(len(q)):
                k=q.popleft()
                c.append(k.val)
                if k.left:
                    q.append(k.left)
                if k.right:
                    q.append(k.right)
            if ak%2!=0:
                c=c[::-1]
            r.append(c)

        print(r)
        return r