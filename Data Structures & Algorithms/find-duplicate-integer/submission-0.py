class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # array of integers nums with n+1 integers each integer is in the range from 1,n there is exactly one repeated integer. Return the repeated integer. So with this property there is at least one of each number to n with one additional number that is repeated. Only that single number is repeated. Doesnt necessarily mean its sequential. Nor does it imply the repeate numbers are next to each other. A rudimentary solution could be sorting the array. and then iterating through one by one to see if there is a repeat number. That would roughly be O(nlogn). If i would like to solve without modifying the array. What approachs can I take? What if i summed the value and got the theoretical value of what it would be from 1,n subtracted the 2 values and then returned that? That would not work because it could replace multiple values with the same value I had it wrong. But i can use a similar principle. If I take some middle value m in the range 1..n then i count the number of values that are <= m if the total count of numbers is greater than m that means the value must be less than m so we move it to the left. If the number is equal we move the middle right basically doing a binary search on the range of possible values

        low,hi = 0, len(nums)-1

        while low<hi:
            mid = (low+hi)//2

            count = sum(x<=mid for x in nums)

            if count>mid:
                hi = mid
            else:
                low = mid+1

        return low
        