class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        shipt =0

        for i in range(len(operations)-1,-1,-1):
            half =1<<i
            if k>half:
                k -=half
                if operations[i]==1:
                    shipt +=1
        return chr(ord('a')+ shipt%26)
        