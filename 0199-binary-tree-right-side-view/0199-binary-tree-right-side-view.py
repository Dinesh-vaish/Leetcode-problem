# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root ==None:
            return []
        ans =[]
        queue =deque()
        queue.append(root)
        while queue:
            temp =root.val
            n =len(queue)
            for i in range(n):
                node =queue.popleft()
                if n-1==i:
                    temp =node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            ans.append(temp)
        return ans
                