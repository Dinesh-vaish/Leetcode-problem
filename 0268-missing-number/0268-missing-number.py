class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n =len(nums)
        total =0
        natualsum =n*(n+1)//2
        for i in nums:
            total +=i
        return natualsum-total



        