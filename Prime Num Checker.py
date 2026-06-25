
n = int(input("Enter a number - "))
for i in range(2,n):
    if n % i == 0:
        print("Not Prime")
        break
    else:
        print("Prime")
        break

# In a for loop
# When i in range(0,n)
# The loop continues till (n-1) and does not include n.
# This is why we start from 0 if we want it to repeat n number of times.