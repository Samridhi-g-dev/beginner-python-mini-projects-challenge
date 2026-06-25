# Making functions
import math

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def sq(a):
    return a*a
def sqrt(a):
    return a**0.5
def sin(p,r,t):
    return ((p*r*t)/100)
def cin(p,r,t):
    ans = p * pow((1+(r/100)),t)
    return ans

# Writing the contents of the calcualator. Listing the functions.
print("Open Calculator")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Simple interest")
print("6.Compound interest")
print("7.Square")
print("8.Square Root")

# Calling the functions depending on request.

func = input("Enter the function you wish to use.")
if func == "1":
    n = int(input("how many numbers do you wish to add? "))
    a = float(input("Enter the first num - "))
    sum = a
    while n>1:
        b = float(input("Enter the next num - "))
        sum = add(sum,b)
        n = n-1
    print("The sum is = ",sum)

elif func == "2":
    n = int(input("how many numbers do you wish to subtract? "))
    a = float(input("Enter the first num - "))
    diff = a
    while n > 1:
        b = float(input("Enter the next num - "))
        diff = sub(diff, b)
        n = n-1
    print("The difference is = ",diff)

elif func == "3":
    n = int(input("how many numbers do you wish to multiply? "))
    a = float(input("Enter the first num - "))
    prod = a
    while n>1:
        b = float(input("Enter the next num - "))
        prod = mul(prod, b)
        n = n - 1
    print("The product is = ",prod)

elif func == "4":
    a = float(input("Enter the first num - "))
    b = float(input("Enter the second num - "))
    quo = div(a,b)
    print("The quotient is = ",quo)

elif func == "5":
    p = float(input("Enter the the principle amount - "))
    r = float(input("Enter the rate of interest - "))
    t = float(input("Enter the time in years - "))
    interest = sin(p,r,t)
    print("The simple interest is = ",interest)

elif func == "6":
    p = float(input("Enter the the principle amount - "))
    r = float(input("Enter the rate of compound interest - "))
    t = float(input("Enter the time in years - "))
    interest = cin(p,r,t)
    print("The compound interest is = ",interest)

elif func == "7":
    a = float(input("Enter the num to be squared - "))
    print("The square is = ", sq(a))

elif func == "8":
    a = float(input("Enter the num to be square rooted - "))
    print("The square root is = ", sqrt(a))

print(" ")
print("Thank you for using this program.")

# The pow function is used to put something as the power of a base.
# E.g.- pow(a,b) where a is the base and b will be the power.
# More functions could be added to the calculator from those previously made like the Factorial, etc.
