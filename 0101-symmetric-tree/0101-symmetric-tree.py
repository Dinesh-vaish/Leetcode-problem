class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def dfs(root1,root2):
            if root1==None and root2==None:
                return True
            if root1==None or root2==None:
                return False
            if root1.val != root2.val:
                return False
            return dfs(root1.left,root2.right)and dfs(root1.right,root2.left)
        return dfs(root,root)