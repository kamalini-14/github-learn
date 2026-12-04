# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        from collections import deque
        if not root:
            return []
        r=[]
        def dfs(a,k,p):
            if not a:
                return
            if not a.left and not a.right and k==targetSum:
                r.append(p)
            print(a.val,k,p)
        
            if a.left:
                dfs(a.left,k+a.left.val,p+[a.left.val])
            if a.right:
                dfs(a.right,k+a.right.val,p+[a.right.val])
        s=root.val
        dfs(root,root.val,[root.val])
        return r