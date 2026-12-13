class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        n =len(nums)

        prefix =[0]*(n+1)

        seen =set()
        for i in range(n-1,-1,-1):
            seen.add(nums[i])
            prefix[i]=len(seen)
        res =[0]*n
        seen =set()
        for i in range(n):
            seen.add(nums[i])
            res[i]=len(seen)-prefix[i+1]
        return res
        