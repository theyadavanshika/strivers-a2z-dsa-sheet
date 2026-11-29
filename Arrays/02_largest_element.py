num = list(map(int, input("Enter numbers separated by space : ").split()))
print(num)

largest = num[0]

for i in range(len(num)):
    if num[i] >= largest:
        largest = num[i]

print(largest)
