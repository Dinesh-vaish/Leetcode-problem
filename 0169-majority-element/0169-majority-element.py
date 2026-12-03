class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n =len(nums)
        coins =0
        for i in range(n):
            if coins ==0:
                ans =nums[i]
            if ans ==nums[i]:
                coins +=1
            else:
                coins -=1
        return ans
