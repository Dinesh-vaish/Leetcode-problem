class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        points =set()
        for l, r in nums:
            for i in range(l,r+1):
                points.add(i)
        return len(points)


        