class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n=len(nums)
        k=0
        for i in range(n):
            if nums[i]!=val:
                nums[i],nums[k]=nums[k],nums[i]
                k +=1
        return k

        