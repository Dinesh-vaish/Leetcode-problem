class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left_prefix =0
        right_prefix =0
        ans =float('inf')
        left =0
        for i in range(len(nums)):
            right_prefix +=nums[i]
            while right_prefix-left_prefix>=target:
                ans =min(ans,i-left+1)
                left_prefix +=nums[left]
                left +=1
        return 0 if ans==float('inf') else ans


        


            


        