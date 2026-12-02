class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero =0
        one =0
        two =0
        for i  in range(len(nums)):
            if nums[i]==0:
                zero +=1
            elif nums[i]==1:
                one +=1
            else:
                two +=1
        indx = 0
        for i in range(zero):
            nums[indx]=0
            indx +=1
        for i in range(one):
            nums[indx]=1
            indx +=1
        for i in range(two):
            nums[indx]=2
            indx +=1
        return nums
        