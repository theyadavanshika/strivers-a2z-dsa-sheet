n = int(input("Enter a number: "))
org = n
temp = n
count = 0
sum = 0

while temp > 0:
    temp = temp // 10
    count += 1

temp = n

while temp > 0:
    digit = temp % 10
    sum += digit**count
    temp = temp // 10

if sum == org:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")
