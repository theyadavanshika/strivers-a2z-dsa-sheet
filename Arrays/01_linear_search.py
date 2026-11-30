import random

num = list(map(int, input("Enter numbers separated by space : ").split()))
target = random.choice(num)
print(f"num = {num} ; target = {target}")

for i in range(len(num)):
    if num[i] == target:
        print(i)
