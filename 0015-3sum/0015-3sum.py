class Solution:
    def threeSum(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        n =len(arr)
        ans =set()

        for i in range(n-2):
            if i>0 and arr[i]==arr[i-1]:
                continue
            left =i+1
            right =n-1
            while left <right:
                sum =arr[i]+arr[left]+arr[right]
                if sum ==0:
                    temp =tuple(sorted([arr[i],arr[left],arr[right]]))
                    ans.add(temp)
                    left +=1
                    right-=1
                elif sum>0:
                    right-=1
                else:
                    left+=1
        return list(map(list,ans))
