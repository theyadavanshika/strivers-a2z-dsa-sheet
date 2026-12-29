class Solution:
    def pascalTriangleI(self, r, c):
        r = r - 1
        c = c - 1
        result = 1
        for i in range(c):
            result = result * (r - i)
            result = result // (i + 1)
        return result
