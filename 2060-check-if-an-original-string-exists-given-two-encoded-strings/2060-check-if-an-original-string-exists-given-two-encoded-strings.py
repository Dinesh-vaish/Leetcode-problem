class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n,m =len(s1),len(s2)
        @cache

        def dfs(i,j,diff):
            if i==n and j==m:
                return diff==0
            if i<n and s1[i].isdigit():
                val,k =0,i

                while k<n and s1[k].isdigit():
                    val =val*10 +int(s1[k])
                    k +=1
                    if dfs(k,j,diff+val):
                        return True
                return False

            if j<m and s2[j].isdigit():
                val,k =0,j
                while k<m and s2[k].isdigit():
                    val =val*10+int(s2[k])
                    k +=1
                    if dfs(i,k,diff-val):
                        return True
                return False
            if diff>0:
                return j<m and dfs(i,j+1,diff-1)
            if diff<0:
                return i<n and dfs(i+1,j,diff+1)
            return i<n and j<m and s1[i]==s2[j] and dfs(i+1,j+1,0)
        return dfs(0,0,0)
        