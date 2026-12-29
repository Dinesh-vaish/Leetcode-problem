# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        xlevel = ylevel = 0
        xparent = yparent = None
        def dfs(root,level,parent):
            nonlocal xlevel, ylevel, xparent, yparent
            if root ==None:
                return 
            if x==root.val:
                xlevel=level
                xparent=parent
            if y==root.val:
                ylevel=level
                yparent=parent
            dfs(root.left,level+1,root)
            dfs(root.right,level+1,root)
        dfs(root,0,None)
        return xlevel == ylevel and xparent != yparent




        