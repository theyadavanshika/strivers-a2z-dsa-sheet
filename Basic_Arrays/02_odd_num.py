elements = input("Enter the elements in an array : ")
numbers = list(map(int, elements.split()))
print(numbers)
n = len(numbers)
print(n)

count = 0
for i in numbers:
    if i % 2 != 0:
        count += 1

print(f"The number of odd element count : {count}")
