class Solution:
    def rearrangeArray(self, nums):
        n = len(nums)

        pos = 0
        neg = 1
        answer = [0] * n

        for i in range(n):
            if nums[i] > 0:
                answer[pos] = nums[i]
                pos += 2
            else:
                answer[neg] = nums[i]
                neg += 2

        return answer
