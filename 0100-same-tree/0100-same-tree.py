class Solution:
    def isSameTree(self, p, q):
        def dfs(p,q):
            if p==None and q==None:
                return True
            if p==None or q==None:
                return False
            if p.val !=q.val:
                return False
            return dfs(p.left,q.left) and dfs(p.right,q.right)
        return dfs(p,q)

        