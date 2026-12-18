class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans =[]
        def backtrack(open, close,combi):
            if open==n and close==n:
                ans.append(combi)
                return 
            if open<n:
                backtrack(open+1,close,combi+'(')
            if close<open:
                backtrack(open,close+1,combi+')')
        backtrack(0,0,"")
        return ans
        


        
        