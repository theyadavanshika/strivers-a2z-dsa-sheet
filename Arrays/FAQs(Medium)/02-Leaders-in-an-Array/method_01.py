class Solution:
    def leaders(self, nums):
        n = len(nums)

        leaders = []
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] < nums[j]:
                    break
            else:
                leaders.append(nums[i])

        return leaders
