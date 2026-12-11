class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        def isvalid(mid):
            freq ={}
            left =0
            for right in range(len(s)):
                freq[s[right]]=freq.get(s[right],0)+1

                if right-left+1>mid:
                    freq[s[left]] -=1
                    if freq[s[left]]==0:
                        del freq[s[left]]
                    left +=1
                if right-left+1 ==mid and len(freq)==mid:
                    return True
            return False
        st =1
        end =len(s)
        ans =0
        while st<=end:
            mid =(st+end)>>1
            if isvalid(mid):
                ans =mid
                st =mid+1
            else:
                end =mid-1
        return ans

            

