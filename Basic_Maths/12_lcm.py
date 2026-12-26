numbers = input("Enter two numbers separated by space: ")
num1, num2 = map(int, numbers.split())

larger = max(num1, num2)

for i in range(larger, num1 * num2 + 1):
    if i % num1 == 0 and i % num2 == 0:
        lcm = i
        break

print("LCM of", num1, "and", num2, "is:", lcm)
