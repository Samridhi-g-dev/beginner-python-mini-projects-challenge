def fact(num):
    if num == 1:
        return num
    else:
        return num * fact(num-1)

number = int(input("Enter num - "))
print(fact(number))



#If the user enters `5`, the function calls would look like this:
#- `fact(5)` calls `fact(4)`
#- `fact(4)` calls `fact(3)`
#- `fact(3)` calls `fact(2)`
#- `fact(2)` calls `fact(1)`
#When `fact(1)` is called, it returns `1`. Then the results are multiplied as the recursion unwinds:
#- `fact(2)` returns `2 * 1 = 2`
#- `fact(3)` returns `3 * 2 = 6`
#- `fact(4)` returns `4 * 6 = 24`
#- `fact(5)` returns `5 * 24 = 120`
#So, `fact(5)` returns `120`, which is the factorial of 5.