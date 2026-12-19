class Solution:
    def lastInteger(self, n: int) -> int:
        head,step,remaining =1,1,n
        left =True
        while remaining>1:
            if not left and remaining%2==0:
                head +=step
            step *=2
            remaining = (remaining+1)//2
            left = not left
        return head
        