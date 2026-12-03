# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        d={}
        for i in range(len(inorder)):
            d[inorder[i]]=i
        p=0
        def bst(l,r):
            nonlocal p
            if l>r:
                return
            v=preorder[p]
            p+=1
            m=inorder.index(v)
            root=TreeNode(v)
            root.left=bst(l,m-1)
            root.right=bst(m+1,r)
            return root
        return bst(0,len(inorder)-1)