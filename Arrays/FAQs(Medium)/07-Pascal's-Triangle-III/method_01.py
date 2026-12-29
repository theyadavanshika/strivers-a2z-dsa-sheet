def pascalTriangleI(r, c):
    r -= 1
    c -= 1
    result = 1
    for i in range(c):
        result = result * (r - i)
        result = result // (i + 1)

    return result


r = int(input("enter the number of rows: : "))
for i in range(1, r + 1):
    for j in range(1, i + 1):
        print(pascalTriangleI(i, j), end=" ")
    print()
