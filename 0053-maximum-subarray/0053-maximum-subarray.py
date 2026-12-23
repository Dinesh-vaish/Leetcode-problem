class Solution:
    def maxSubArray(self, n: list[int]) -> int:
        max_sum =n[0]
        currSum =0
        for num in n:
            currSum +=num
            max_sum =max(max_sum,currSum)
            if currSum<0:
                currSum=0
                continue
            
        return max_sum