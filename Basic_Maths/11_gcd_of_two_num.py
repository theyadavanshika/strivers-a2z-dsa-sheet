numbers = input("Enter two numbers separated by space: ")
num1, num2 = map(int, numbers.split())

smaller = min(num1, num2)

for i in range(smaller, 0, -1):
    if num1 % i == 0 and num2 % i == 0:
        gcd = i
        break

print("GCD of", num1, "and", num2, "is:", gcd)
