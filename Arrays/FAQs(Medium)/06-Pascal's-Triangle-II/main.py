class Solution:
    def pascalTriangleII(self, r):
        result = 1
        ans = [1]

        for i in range(1, r):
            result = result * (r - i) // i
            ans.append(result)

        return ans
