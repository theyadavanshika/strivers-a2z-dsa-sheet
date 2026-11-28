n = int(input("Enter a number : "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    for k in range(n - i):
        print(" ", end=" ")
    for l in range(n - i):
        print(" ", end=" ")
    for m in range(i, 0, -1):
        print(m, end=" ")
    print()
