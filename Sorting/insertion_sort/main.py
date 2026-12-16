# non-decreasing order
class Solution:
    def insertionSort(self, nums):
        n = len(nums)

        for i in range(n - 1):
            for j in range(i + 1, 0, -1):
                if nums[j - 1] > nums[j]:
                    temp = nums[j]
                    nums[j] = nums[j - 1]
                    nums[j - 1] = temp

        return nums
