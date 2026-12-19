class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans =[]
        curr =[]
        def generate(target,index):
            if target==0:
                ans.append(curr.copy())
                return
            if target<0 or index>=len(candidates):
                return
            curr.append(candidates[index])
            generate(target-candidates[index],index)
            curr.pop()
            generate(target,index+1)
        generate(target,0)
        return ans
            

        