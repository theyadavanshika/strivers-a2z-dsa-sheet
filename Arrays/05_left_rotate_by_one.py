num = list(map(int, input("Enter numbers separated by space : ").split()))
print(num)

last_element = num[0]
for i in range(len(num) - 1):
    num[i] = num[i + 1]
num[len(num) - 1] = last_element


print(num)
