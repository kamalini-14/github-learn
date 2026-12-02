# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        if not root:
            return 0
        from collections import deque
        c=0
        def dfs(a,k):
            nonlocal c
            print(a.val)
            if not a:
                return 
            if k==targetSum:
                c+=1
            if a.left:
                dfs(a.left,a.left.val+k)
            if a.right:
                dfs(a.right,a.right.val+k)
        q=deque([root])
        while q:
            ak=q.popleft()
            dfs(ak,ak.val)
            if ak.left:
                q.append(ak.left)
            if ak.right:
                q.append(ak.right)
        return c