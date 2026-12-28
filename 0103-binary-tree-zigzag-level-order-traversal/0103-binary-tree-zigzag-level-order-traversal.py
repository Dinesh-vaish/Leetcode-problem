# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ans =[]
        if root==None:
            return ans
        flag =False
        queue =deque()
        queue.append(root)
        while queue:
            arr =[]
            for i in range(len(queue)):
                node =queue.popleft()
                arr.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            ans.append(arr[::-1] if flag else arr)
            flag =not flag
        return ans
                    
                

        