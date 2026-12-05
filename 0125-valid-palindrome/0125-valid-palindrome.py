class Solution:
    def isPalindrome(self, s: str) -> bool:
        n =len(s)
        ans =""
        for ch in s:
            if ch.isalnum():
                ans +=ch.lower()
        return ans==ans[::-1]


        