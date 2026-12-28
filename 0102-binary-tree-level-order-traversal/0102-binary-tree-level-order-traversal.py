# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ans =[]
        def dfs(root,lavel):
            if root==None:
                return []
            if lavel==len(ans):
                ans.append([])
            ans[lavel].append(root.val)
            dfs(root.left,lavel+1)
            dfs(root.right,lavel+1)
        dfs(root,0)
        return ans
        