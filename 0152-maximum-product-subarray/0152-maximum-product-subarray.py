class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prefix =1
        suffix=1
        ans =float('-inf')
        n =len(nums)

        for i in range(n):
            if prefix==0:
                prefix =1
            if suffix==0:
                suffix =1
            prefix *=nums[i]
            suffix *=nums[n-1-i]
            ans =max(ans,max(suffix,prefix))
        return ans
        # curr_max = nums[0]
        # curr_min = nums[0]
        # ans = nums[0]

        # for i in range(1, len(nums)):
        #     num = nums[i]

        #     if num < 0:
        #         curr_max, curr_min = curr_min, curr_max

        #     curr_max = max(num, curr_max * num)
        #     curr_min = min(num, curr_min * num)

        #     ans = max(ans, curr_max)

        # return ans