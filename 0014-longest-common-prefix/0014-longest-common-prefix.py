class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs)==0:
            return ""
        strs.sort()
        st =strs[0]
        n =len(strs)
        end =strs[n-1]
        m =min(len(st),len(end))
        ans =""

        for i in range(m):
            if st[i]==end[i]:
                ans +=st[i]
            else:
                return ans
        return ans
        