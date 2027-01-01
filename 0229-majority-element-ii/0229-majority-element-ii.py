class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        n = len(nums)
        jhola = {}
        mini = (n//3)+1
        ans = []

        for i in range(n):
            num = nums[i]
            if num in jhola:
                jhola[num]+=1
            else:
                jhola[num] = 1

            if jhola[num] == mini:
                ans.append(num)

            if len(ans) == 2:
                break

        return ans            


            

        