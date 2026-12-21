nums = [1, 1, 1, 2, 1, 2]
n = len(nums)

counts = {}

for i in range(n):
    if nums[i] in counts:
        counts[nums[i]] += 1
    else:
        counts[nums[i]] = 1

max_key = max(counts, key=counts.get)
print(max_key)
