class Solution:
    def selectionSort(self, nums):
        n = len(nums)
        for i in range(n - 1):
            min_index = i
            for j in range(i, n):
                if nums[j] < nums[min_index]:
                    min_index = j
            temp = nums[min_index]
            nums[min_index] = nums[i]
            nums[i] = temp

        return nums
