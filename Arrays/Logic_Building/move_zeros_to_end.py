nums = [0, 0, 0, 1, 3, -2]
n = len(nums)

j = 0
for i in range(n):
    if nums[i] != 0:
        temp = nums[i]
        nums[i] = nums[j]
        nums[j] = temp
        j += 1

print(nums)
