class Solution:
    def leaders(self, nums):
        n = len(nums)

        leaders = []

        maximum = nums[n - 1]
        leaders.append(maximum)

        for i in range(n - 2, -1, -1):
            if nums[i] > maximum:
                maximum = nums[i]
                leaders.append(maximum)

        leaders.reverse()
        return leaders
