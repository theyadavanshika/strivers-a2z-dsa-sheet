n = int(input("Enter a number: "))
num_list = []

while n > 0:
    digit = n % 10
    num_list.append(digit)
    n = n // 10

print("Largest digit:", max(num_list))
