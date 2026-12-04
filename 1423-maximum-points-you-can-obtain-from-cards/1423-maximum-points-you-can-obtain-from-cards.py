class Solution:
    def maxScore(self, nums: list[int], k: int) -> int:
        n =len(nums)

        lsum =sum(nums[:k])
        rsum = 0
        maxsum =lsum
        rind = n-1

        for i in range(k-1,-1,-1):
            lsum -=nums[i]
            rsum +=nums[rind]
            rind-=1
            maxsum =max(maxsum,lsum+rsum)
        return maxsum
             

        