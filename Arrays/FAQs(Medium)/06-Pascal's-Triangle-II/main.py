r = int(input("Enter the row : "))


def pascalTriangleI(r, c):
    r = r - 1
    c = c - 1
    result = 1
    for i in range(c):
        result = result * (r - i)
        result = result // (i + 1)
    return result


for j in range(1, r + 1):
    print(pascalTriangleI(r, j), end=" ")
