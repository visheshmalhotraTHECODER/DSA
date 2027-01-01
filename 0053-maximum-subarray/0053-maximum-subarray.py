class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        n = len(nums)

        maxi = float('-inf')

        currsum = 0

        for i  in range(n):
            currsum += nums[i]

            if currsum > maxi:
                maxi = currsum
            if currsum < 0:
                currsum = 0
        return maxi            

        