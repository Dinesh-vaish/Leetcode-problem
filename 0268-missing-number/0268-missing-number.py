class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n =len(nums)
        nums.sort()
        st =0
        end =n-1
        while st<=end:
            mid =st +(end-st)//2
            if nums[mid]==mid:
                st =mid+1
            else:
                end = mid-1
        return st



        