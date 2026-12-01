class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m =len(accounts)
        n =len(accounts[0])
        result =0
        for i in range(m):
            ans =0
            for j in range(n):
                ans +=accounts[i][j]
            result = max(ans,result)
        return result

        