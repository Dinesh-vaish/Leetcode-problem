class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        n =len(s)
        diff =[0]*(n+1)

        for l,r,shipt in shifts:
            if shipt==1:
                diff[l] +=1
                diff[r+1] -=1
            else:
                diff[l] -=1
                diff[r+1] +=1
        curr =0
        ans =""
        for i in range(n):
            curr +=diff[i]

            shipt =curr%26
            ch = chr((ord(s[i])-ord('a') +shipt)%26+ord('a'))
            ans+=ch
        return ans

        