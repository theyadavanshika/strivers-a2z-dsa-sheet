array = list(map(int, input().split()))
reversed_array = []
for i in range(len(array) - 1, -1, -1):
    reversed_array.append(array[i])

print(reversed_array)
