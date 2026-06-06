num = 10

if num > 0:
    print("Positive Number")
else:
    print("Negative Number")


num = 7

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number") 


a = 20
b = 15

if a > b:
    print("Greater Number =", a)
else:
    print("Greater Number =", b) 


age = 20

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")       


num = 25

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 5")   


year = 2024

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")  


ch = 'a'

if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
    print("Vowel")
else:
    print("Consonant")    


a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)       


marks = 82

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")    


num = 75

if num >= 1 and num <= 100:
    print("Number is within range")
else:
    print("Number is outside range")    