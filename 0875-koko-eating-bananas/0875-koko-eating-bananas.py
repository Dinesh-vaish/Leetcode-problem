class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        st = 1
        end =max(piles)
        ans=end
        while st<=end:
            mid =st +(end-st)//2
            hr =0
            for i in piles:
                hr += (i + mid -1) // mid
            if hr<=h:
                ans =mid
                end =mid-1
            else:
                st =mid+1
        return ans


        