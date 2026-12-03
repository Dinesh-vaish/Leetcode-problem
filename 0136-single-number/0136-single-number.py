class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        seen =set()
        n =len(nums)
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                seen.remove(i)
        return seen.pop()
        