nums1 = [3, 4, 4, 4]
nums2 = [6, 7, 7]

n = len(nums1)
m = len(nums2)

sorted_array = []
i = 0
j = 0

while i < n and j < m:

    if nums1[i] == nums2[j]:
        if not sorted_array or sorted_array[-1] != nums1[i]:
            sorted_array.append(nums1[i])
        i += 1
        j += 1

    elif nums1[i] < nums2[j]:
        if not sorted_array or sorted_array[-1] != nums1[i]:
            sorted_array.append(nums1[i])
        i += 1

    else:
        if not sorted_array or sorted_array[-1] != nums2[j]:
            sorted_array.append(nums2[j])
        j += 1

while i < n:
    if not sorted_array or sorted_array[-1] != nums1[i]:
        sorted_array.append(nums1[i])
    i += 1

while j < m:
    if not sorted_array or sorted_array[-1] != nums2[j]:
        sorted_array.append(nums2[j])
    j += 1

print(sorted_array)
