from functools import lru_cache
class Solution:
    def minDifficulty(self, job: list[int], d: int) -> int:
        n =len(job)

        if n<d:
            return -1

        @ lru_cache(None)

        def solve(i,days):
            if days==1:
                return max(job[i:])
            best =float('inf')
            today =0

            for j in range(i,n-days+1):
                today =max(today,job[j])
                best =min(best,today+solve(j+1,days-1))
            return best
        return solve(0,d)

        