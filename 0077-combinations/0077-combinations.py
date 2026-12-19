class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        ans =[]
        curr =[]
        seen =set()
        def generate(j):
            if len(curr)==k:
                ans.append(curr.copy())
                return
            for i in range(j,n+1):
                if i not in seen:
                    curr.append(i)
                    seen.add(i)
                    generate(i+1)
                    curr.pop()
                    seen.remove(i)
        generate(1)
        return ans
                

        
                
            

        