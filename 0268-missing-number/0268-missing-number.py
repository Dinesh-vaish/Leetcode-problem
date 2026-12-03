class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        s =(nums)
        n =len(s)
        for i in range(n):
            if i not in nums:
                return i
        return i+1


        