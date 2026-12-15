class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        diff =[0]*102
        for l,r in nums:
            diff[l] +=1
            diff[r+1] -=1
        curr =0
        ans =0

        for i in range(1,102):
            curr +=diff[i]
            if curr>0:
                ans +=1
        return ans


        