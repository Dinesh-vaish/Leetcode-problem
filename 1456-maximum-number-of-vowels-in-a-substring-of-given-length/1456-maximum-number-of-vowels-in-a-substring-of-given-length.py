class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        cnt =0
        mixcnt =0
        seen ="aeiou"
        for i in range(k):
            if s[i] in seen:
                cnt +=1
        mixcnt =cnt
        for i in  range(k,len(s)):
            if s[i] in seen:
                cnt +=1
            if s[i-k] in seen:
                cnt -=1
            mixcnt =max(cnt,mixcnt)
        return mixcnt

        

        