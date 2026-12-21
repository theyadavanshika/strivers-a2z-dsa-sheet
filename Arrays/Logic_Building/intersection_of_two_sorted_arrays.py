nums1 = [-45, -45, 0, 0, 2]
nums2 = [-50, -45, 0, 0, 5, 7]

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

print(intersection_array)
