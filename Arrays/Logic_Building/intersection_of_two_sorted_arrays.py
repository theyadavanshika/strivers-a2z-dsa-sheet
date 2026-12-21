class Solution:
    def intersectionArray(self, nums1, nums2):
        n = len(nums1)
        m = len(nums2)

        intersection_array = []

        i = 0
        j = 0

        while i < n and j < m:
            if nums1[i] == nums2[j]:
                intersection_array.append(nums1[i])
                i += 1
                j += 1
            elif nums1[i] < nums2[j]:
                i += 1
            else:
                j += 1

        return intersection_array
