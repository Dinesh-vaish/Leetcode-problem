class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        def minsum():
            ans =nums[0]
            curr =nums[0]
            for i in range(1,len(nums)):
                curr =min(curr+nums[i],nums[i])
                ans  =min(ans,curr)
            return ans
        def maxsum():
            ans =nums[0]
            curr =nums[0]
            for i in range(1,len(nums)):
                curr =max(curr+nums[i],nums[i])
                ans  =max(ans,curr)
            return ans
        maxsum_ =maxsum()
        minsum_ =minsum()
        return max(abs(maxsum_),abs(minsum_))

        