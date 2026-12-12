class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left =0
        curr =0
        ans=float('inf')
        for right in range(len(nums)):
            lenth=0
            curr +=nums[right]
            while curr>=target:
                ans =min(right-left+1,ans)
                curr -=nums[left]
                left +=1
        return 0 if ans==float('inf') else ans


        


            


        