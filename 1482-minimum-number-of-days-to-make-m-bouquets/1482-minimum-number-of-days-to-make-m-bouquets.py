class Solution:
    def minDays(self, arr: list[int], m: int, k: int) -> int:
        n =len(arr)
        if k*m>n:
            return -1

        def isvalid(i):
            cnt =0
            ans =0
            for j in range(n):
                if arr[j]<=i:
                    cnt +=1
                else:
                    ans +=cnt//k 
                    cnt =0
            ans +=cnt//k
            if ans>=m:
                return True
            return False
        st =min(arr)
        end =max(arr)
        result =0
        while st<=end:
            mid =(st+end)>>1
            if isvalid(mid):
                result =mid
                end =mid-1
            else:
                st =mid+1    
        return result

        

        