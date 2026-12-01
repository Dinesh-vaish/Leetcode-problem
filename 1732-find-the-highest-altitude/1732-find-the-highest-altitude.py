class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        ans  =0
        max_ans =0
        for i in range(len(gain)):
            ans +=gain[i]
            max_ans =max(ans,max_ans)
        return max_ans

        