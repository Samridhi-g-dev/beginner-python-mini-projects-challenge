# Pattern 1
num = int(input("Enter a number: "))
m = (2*num)-2
for i in range(0,num):
    for j in range(0,m):
        print(end=" ")
    m=m-1
    for j in range(0,i+1):
        print("x", end=" ")
    print(" ")

# Pattern 2

num = int(input("Enter a number: "))
m = (2*num)-2
for i in range(0,num):
    for j in range(0,m):
        print(end=" ")
    m=m-1
    for j in range(0,i+1):
        print("x", end="")
    print(" ")

# Pattern 3

num = int(input("Enter a number: "))
m = (2*num)-2
for i in range(0,num):
    for j in range(0,m):
        print(end="")
    m=m-1
    for j in range(0,i+1):
        print("x", end="")
    print(" ")
