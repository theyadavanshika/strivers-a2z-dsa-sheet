class Solution:
    def pascalTriangleIII(self, n):
        ans = []
        curr_arr = []
        prev_arr = []
        for i in range(n):
            for j in range(i + 1):
                if j == 0 or j == i:
                    curr_arr.append(1)
                else:
                    total = prev_arr[j - 1] + prev_arr[j]
                    curr_arr.append(total)
            ans.append(curr_arr)
            prev_arr = curr_arr
            curr_arr = []

        return ans
