for i in range(1, 11):
    print(i)


for i in range(10, 0, -1):
    print(i)


for i in range(2, 21, 2):
    print(i)


for i in range(1, 21, 2):
    print(i)    


total = 0

for i in range(1, 101):
    total += i

print("Sum =", total)  


num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()   


name = "Python"

for ch in name:
    print(ch)     


num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)


for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()