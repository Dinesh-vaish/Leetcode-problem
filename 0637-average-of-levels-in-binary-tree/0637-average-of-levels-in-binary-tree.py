# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        ans =[]
        queue =deque()
        queue.append(root)
        while queue:
            sum =0
            cnt =0
            for i in range(len(queue)):
                node =queue.popleft()
                sum += node.val
                cnt +=1
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            ans.append(sum/cnt)
        return ans


        