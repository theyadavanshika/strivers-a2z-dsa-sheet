n = int(input("Enter a number: "))
palindrome = 0

while n > 0:
    digit = n % 10
    print(digit, end="")
    palindrome = palindrome * 10 + digit
    n = n // 10

print()

if palindrome == n:
    print("True")
else:
    print("False")
