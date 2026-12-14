class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:

        diff = [0]*n

        for l,r,x in bookings:
            diff[l-1] +=x
            if r<n:
                diff[r] -=x
        for i in range(1,n):
            diff[i] += diff[i-1]
        return diff