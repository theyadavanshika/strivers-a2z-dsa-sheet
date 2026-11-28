n = int(input("enter a number : "))

for i in range(2 * n):

    if i < n:
        for j in range(n - i - 1):
            print(" ", end=" ")
        for k in range(2 * i + 1):
            print("*", end=" ")
    else:
        for j in range(i - n):
            print(" ", end=" ")
        for k in range(2 * (2 * n - i - 1) + 1):
            print("*", end=" ")
    print()
