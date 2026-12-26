n = int(input("Enter a number: "))
divisor = []

for i in range(1, n):
    if n % i == 0:
        divisor.append(i)

print("Divisors:", divisor)

if sum(divisor) == n:
    print(n, "is a perfect number.")
else:
    print(n, "is not a perfect number.")
