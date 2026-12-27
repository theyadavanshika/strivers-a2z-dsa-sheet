n = int(input("Enter the number of elements in an array: "))
list = []

for i in range(1, n + 1):
    arr = int(input(f"Enter number {i} :  "))
    list.append(arr)

is_sorted = True
for i in range(len(list) - 1):
    if list[i] > list[i + 1]:
        is_sorted = False
        break

print(is_sorted)
