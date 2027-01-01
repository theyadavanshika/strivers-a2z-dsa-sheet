class Solution:
    def twoSum(self, nums, target):
        already_visited = {}

        for index, value in enumerate(nums):
            compliment = target - value
            if compliment not in already_visited:
                already_visited[value] = index
            else:
                return [already_visited[compliment], index]
