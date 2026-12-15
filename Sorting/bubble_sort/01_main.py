nums = [7, 4, 1, 5, 3]
n = len(nums)

for i in range(n - 1, 0, -1):
    for j in range(i):
        if nums[j] > nums[j + 1]:
            temp = nums[j + 1]
            nums[j + 1] = nums[j]
            nums[j] = temp

print(nums)
