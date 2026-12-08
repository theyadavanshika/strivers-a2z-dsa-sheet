class Solution:
    def rotateArray(self, nums, k: int) -> None:
        n = len(nums)
        k = k % n

        temp = nums[:k]

        for i in range(n - k):
            nums[i] = nums[i + k]

        for i in range(k):
            nums[n - k + i] = temp[i]

        print(nums)
