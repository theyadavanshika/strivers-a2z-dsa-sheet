n = int(input("Enter a number: "))
count = 0

for i in range(2, n + 1):
    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            break
    else:
        count += 1

print("Number of prime numbers till", n, "is:", count)
