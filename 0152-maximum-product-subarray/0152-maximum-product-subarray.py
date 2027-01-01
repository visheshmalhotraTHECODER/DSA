class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        pref = 1
        suff = 1
        maxi = float('-inf')

        for i in range(n):
            if pref == 0:
                pref = 1
            if suff == 0:
                suff = 1

            pref *= nums[i]
            suff *= nums[n - 1 - i]

            maxi = max(maxi, pref, suff)

        return maxi



        