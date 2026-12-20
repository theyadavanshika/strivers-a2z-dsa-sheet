nums1 = [3, 4, 4, 4]
nums2 = [6, 7, 7]

sorted_set = set()
for i in nums1:
    sorted_set.add(i)

for j in nums2:
    sorted_set.add(j)

print(list(sorted_set))
