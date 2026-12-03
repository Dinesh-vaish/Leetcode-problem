class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n =len(nums)
        prefix =0
        sufix =0
        for i in range(n):
            prefix =sum(nums[:i])
            sufix =sum(nums[i+1:])
            if prefix==sufix:
                return i
        return -1
        