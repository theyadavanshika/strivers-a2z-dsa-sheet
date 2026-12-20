nums = [0, 2, 3, 1, 4]
n = len(nums)

expected_sum = int((n * (n + 1)) // 2)

actual_sum = sum(nums)

missing_num = expected_sum - actual_sum
print(missing_num)
