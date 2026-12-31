nums = [1, 3, 5, -7, 6, -3]
target = 0
n = len(nums)

for i in range(n):
    for j in range(i, n):
        if nums[i] + nums[j] == target:
            if i == j:
                continue
            print(f"{i},{j}")
            exit
