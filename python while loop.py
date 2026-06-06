i = 1

while i <= 10:
    print(i)
    i += 1


i = 10

while i >= 1:
    print(i)
    i -= 1 
    

i = 2

while i <= 20:
    print(i)
    i += 2    


i = 1

while i <= 20:
    print(i)
    i += 2 


i = 1
total = 0

while i <= 100:
    total += i
    i += 1

print("Sum =", total)


num = 5
i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1


num = 12345
count = 0

while num > 0:
    count += 1
    num //= 10

print("Digits =", count)


num = 12345
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed Number =", reverse)


num = 5
fact = 1
i = 1

while i <= num:
    fact = fact * i
    i += 1

print("Factorial =", fact)


correct_password = "python123"

password = input("Enter Password: ")

while password != correct_password:
    print("Incorrect Password")
    password = input("Enter Password Again: ")

print("Login Successful")