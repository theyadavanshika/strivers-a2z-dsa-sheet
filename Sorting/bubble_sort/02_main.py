class Solution:
    def bubbleSort(self, nums):
        n = len(nums)

        for i in range(n - 1, 0, -1):
            swapped = False
            for j in range(i):
                if nums[j] > nums[j + 1]:
                    temp = nums[j + 1]
                    nums[j + 1] = nums[j]
                    nums[j] = temp
                    swapped = True

            if swapped == False:
                break

        return nums
